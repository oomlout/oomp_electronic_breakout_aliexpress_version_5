"""Prepare one visible in-app browser capture or import its JSON receipt from stdin."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import sys
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit

import yaml
from PIL import Image, ImageDraw, ImageOps

ROOT = Path(__file__).resolve().parent
CACHE = "web_aliexpress"


def board(key):
    base = ROOT / "config/part_details"
    if key.isdecimal():
        matches = [p.parent.name for p in base.glob("*/working.yaml")
                   if re.search(rf"^shortlist_rank: ['\"]?{int(key)}['\"]?\s*$", p.read_text("utf-8"), re.M)]
        if len(matches) != 1:
            raise ValueError("Use an unambiguous OOMP ID")
        key, = matches
    if not re.fullmatch(r"electronic_breakout_[a-z0-9_]+", key):
        raise ValueError("Invalid OOMP ID")
    data = yaml.safe_load((base/key/"working.yaml").read_bytes())
    url = data["webpage_aliexpress"]
    found = re.fullmatch(r"https://www\.aliexpress\.com/item/(\d+)\.html(?:[?#].*)?", url)
    if not found or found[1] != str(data["part_number_aliexpress"]):
        raise ValueError("Check listing number against the YAML")
    return key, url, data.get("listing_review", {}).get("selected_variant", data.get("variant", ""))


def matches_download_stem(path, expected):
    """Accept a browser's numbered duplicate only after matching the complete source stem."""
    return bool(expected.stem and re.fullmatch(
        re.escape(expected.stem) + r"(?: \([1-9][0-9]*\))?", path.stem))


def store_asset(asset, roles, folder, stage):
    path = Path(asset["path"]).resolve(strict=True)
    if path.parent != folder or not path.is_file() or path.stem != asset["id"]:
        raise ValueError("Asset outside browser bundle")
    url = urlsplit(asset["url"])
    if url.scheme != "https" or not (url.hostname or "").endswith((".aliexpress-media.com", ".alicdn.com", ".aliexpress.com")):
        raise ValueError("Unexpected supplier image host")
    record = dict(roles=roles, url="https://" + url.hostname + url.path)
    if roles == ["manual"]:
        if asset["kind"] != "pdf":
            raise ValueError("Expected seller PDF")
        with path.open("rb") as stream:
            if stream.read(5) != b"%PDF-":
                raise ValueError("Invalid PDF")
        suffix = "pdf"
    else:
        with Image.open(path) as im:
            if asset["kind"] != "image" or im.format not in {"JPEG","PNG","WEBP","AVIF","GIF"} or min(im.size) <= 100:
                raise ValueError("Unsupported or placeholder image")
            im.load()
            suffix = im.format.lower().replace("jpeg", "jpg")
            record["pixels"] = list(im.size)
    dest = stage / (roles[0]+"."+suffix)
    shutil.copyfile(path, dest)
    record.update(file=dest.name, sha256=sha256(dest.read_bytes()).hexdigest())
    return record


def description_panels(images, missing):
    """Preserve seller numbering, including shared gallery files and rejected strips."""
    panels = {role: item for item in images for role in item["roles"]
              if role.startswith("description-")}
    for role in missing:
        if re.fullmatch(r"description-[0-9]{2,3}", role):
            panels.setdefault(role, None)
    return sorted(panels.items(), key=lambda pair: int(pair[0].split("-")[1]))


def preview(folder, images, missing=()):
    _sheet(folder, "preview.jpg", [(im["file"], im) for im in images])
    panels = description_panels(images, missing)
    if panels:
        _sheet(folder, "description_panels.jpg", panels)


def _sheet(folder, filename, entries):
    sheet = Image.new("RGB", (720, 284*((len(entries)+2)//3)), "white")
    draw = ImageDraw.Draw(sheet)
    for index, (label, item) in enumerate(entries):
        x, y = 240*(index % 3), 284*(index//3)
        draw.text((x+8,y+238),label,fill="black",font_size=15)
        if item is None:
            draw.rectangle((x+4,y+4,x+235,y+228), fill="#f4f4f1")
            draw.text((x+16,y+108),"Check on live listing",fill="#674219",font_size=16)
            continue
        with Image.open(folder/item["file"]) as im:
            thumb = ImageOps.contain(im.convert("RGB"), (232, 232))
            sheet.paste(thumb, (x+(240-thumb.width)//2, y+(232-thumb.height)//2))
        details = " x ".join(map(str,item["pixels"])) + " px"
        if label != item["file"]:
            details += "   " + item["file"]
        draw.text((x+8,y+258),details,fill="#405352",font_size=12)
    sheet.save(folder/filename, quality=91)


def save(key, receipt, manual_path=None, downloads=()):
    key, url, variant = board(key)
    if receipt["url"] != urlsplit(url)._replace(query="", fragment="").geturl():
        raise ValueError("Wrong item for this board")
    if variant and variant != receipt["variant"]:
        raise ValueError("Confirm the configured variant in the visible tab")
    record = {k: receipt[k].strip() for k in ("url","title","seller","variant","specs","description")}
    record["selected_options"] = receipt.get("options", [])

    def tokens(value):
        return " " + " ".join(re.findall(r"\d+(?:\.\d+)?|[^\W\d_]+", value.casefold())) + " "

    for name in record["selected_options"]:
        if not tokens(name).strip() or tokens(name) not in tokens(variant):
            raise ValueError("Selected option conflicts with YAML")
    if not all(record[k] for k in ("title","seller","specs")):
        raise ValueError("Incomplete listing")
    if receipt.get("manual"):
        manual = urlsplit(receipt["manual"])
        if manual.scheme != "https" or not (manual.hostname or "").endswith((".aliexpress-media.com", ".alicdn.com", ".aliexpress.com")):
            raise ValueError("Unexpected manual host")
        record["manual"] = "https://" + manual.hostname + manual.path
    assets = {}
    for bundle_path in [receipt["manifest"], *receipt.get("extra_manifests", [])]:
        manifest = Path(bundle_path).resolve(strict=True)
        for a in json.loads(manifest.read_bytes())["assets"]:
            assets[a["id"]] = a, manifest.parent
    requested = dict(receipt["files"])
    # Only accept paths explicitly passed on the command line. A supplier
    # field or a receipt must never select a local file to import.
    direct = set()
    for role, filename in downloads:
        if (role in direct or not re.fullmatch(r"(?:gallery|selected|description)-[0-9]{2,3}", role)
                or role not in receipt.get("missing", [])):
            raise ValueError("Expected a missing image role")
        url = receipt.get("media_urls", {}).get(role)
        local = Path(filename).resolve(strict=True)
        expected = Path(urlsplit(url or "").path)
        if not url or not matches_download_stem(local, expected):
            raise ValueError("Image filename differs from the listing")
        if local.suffix != expected.suffix:
            # Some browsers name negotiated images by the delivered format.
            if expected.suffix.lower() not in {".jpg", ".jpeg", ".png"} or local.suffix.lower() not in {".avif", ".webp"}:
                raise ValueError("Image filename differs from the listing")
            with Image.open(local) as im:
                if "." + im.format.lower() != local.suffix.lower():
                    raise ValueError("Download extension disagrees with image format")
        # A gallery rendition and its original panel can share a source
        # stem but have different download extensions and resolutions.
        aid = ("download", local.name)
        if aid in assets or aid in requested:
            raise ValueError("Duplicate asset identifier")
        direct.add(role)
        assets[aid] = dict(id=local.stem,kind="image",url=url,path=str(local)), local.parent
        requested[aid] = [role]
    if manual_path is not None:
        expected = Path(urlsplit(record.get("manual","")).path)
        if ("manual" not in record or manual_path.suffix != expected.suffix
                or not matches_download_stem(manual_path,expected)):
            raise ValueError("Manual filename differs from the listing")
        manual_path = manual_path.resolve(strict=True)
        aid = manual_path.stem
        assets[aid] = dict(id=aid,kind="pdf",url=record["manual"],path=str(manual_path)), manual_path.parent
        requested = {k:v for k,v in requested.items() if v != ["manual"]}
        requested[aid] = ["manual"]
    target = ROOT/"parts"/key/CACHE
    if target.resolve() != target:
        raise ValueError("Refusing a redirected cache")
    now = datetime.now(timezone.utc)
    folder = target / now.strftime("%Y%m%dT%H%M%S%fZ")
    files, missing = [], list(receipt.get("missing", []))
    seen = set()
    # A new study may have only a source YAML. Create its output folder
    # after validation so failed captures never leave empty part folders.
    (ROOT/"build").mkdir(exist_ok=True)
    with TemporaryDirectory(dir=ROOT/"build", prefix="listing-") as tmp:
        stage = Path(tmp)/"capture"
        stage.mkdir()
        for aid, roles in requested.items():
            if not roles or any(not re.fullmatch(r"(?:gallery|selected|description)-[0-9]{2,3}|manual", r)
                                or r in seen for r in roles):
                raise ValueError("Invalid or repeated image label")
            seen.update(roles)
            if aid not in assets:
                missing.extend(roles)
                continue
            try:
                asset, source = assets[aid]
                item = store_asset(asset, roles, source, stage)
            except (OSError, ValueError) as error:
                print(roles, error, file=sys.stderr)
                missing.extend(roles)
                continue
            files.append(item)
            if roles[0] in direct:
                for other in missing:
                    if (other not in seen and other not in direct
                            and re.fullmatch(r"(?:gallery|selected|description)-[0-9]{2,3}", other)
                            and receipt["media_urls"].get(other) == asset["url"]):
                        roles.append(other)
                        seen.add(other)
                missing = [r for r in missing if r not in roles]
            if roles == ["manual"] and "manual" in missing:
                missing.remove("manual")
        images = [f for f in files if "pixels" in f]
        if not any(r.startswith("gallery-") for f in images for r in f["roles"]):
            raise ValueError("No usable gallery images, previous cache unchanged")
        if not record["description"] and not any(r.startswith("description-") for f in images for r in f["roles"]):
            missing.append("description")
        if "manual" in record and not any(f["roles"] == ["manual"] for f in files):
            missing.append("manual")
        record.update(oomp_id=key, captured_utc=now.isoformat(), assets=files, missing=sorted(set(missing)),
                      source="Visible AliExpress item in in-app browser", status="partial" if missing else "captured")
        for k in ("description","specs"):
            text = record[k] or "\n".join(f["file"] for f in images if any(
                r.startswith("description-") for r in f["roles"]))
            (stage/(k+".txt")).write_text(text+"\n",encoding="utf-8")
        preview(stage, images, missing)
        (stage/"listing.json").write_text(json.dumps(record,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
        target.mkdir(parents=True,exist_ok=True)
        stage.rename(folder)
    print(folder.relative_to(ROOT), len(images), "images.", record["status"], record["missing"])
    return folder


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("part", help="OOMP ID or shortlist rank")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--save", action="store_true", help="Read a browser receipt as UTF-8 JSON on stdin")
    mode.add_argument("--script", action="store_true", help="Include the Computer Use function definitions")
    parser.add_argument("--manual", type=Path, help="PDF downloaded from the listing's manual link in Computer Use")
    parser.add_argument("--image", nargs=2, action="append", metavar=("ROLE", "FILE"), default=[],
                        help="Missing image saved directly in the browser. Repeat for different roles.")
    args = parser.parse_args()
    if (args.manual or args.image) and not args.save:
        parser.error("--manual and --image require --save")
    if args.save:
        save(args.part, json.load(sys.stdin), args.manual, args.image)
    else:
        key, url, variant = board(args.part)
        if args.script:
            print((ROOT/"kicad_agents/capture_aliexpress.js").read_text("utf-8"))
        print("//", key, "\n// In cua_repl, load kicad_agents/capture_aliexpress.js once.")
        print(f"let item = await openAliItem({json.dumps(url)})")
        print("// Inspect this item and confirm the selected option before running the next line.")
        print(f"let receipt = await captureAliItem(item, {json.dumps(url)}, {json.dumps(variant)})")
        print("nodeRepl.write(receipt)")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError) as exc:
        raise SystemExit(str(exc)) from exc
