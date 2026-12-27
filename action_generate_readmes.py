"""Refresh the two landing pages for each built part without running CAD tools."""
from hashlib import sha256
from html import escape
from pathlib import Path
from urllib.parse import quote
import re

import yaml
from oomp_labels import board_labels
from readme_gallery import gallery, grid
import action_generate_navigation as navigation
import catalogue_pages

ROOT = Path(__file__).resolve().parent
START = "<!-- oomp:readme:start -->"
END = "<!-- oomp:readme:end -->"


def update(path, body):
    """Only replace our generated block. Keep hand-written text outside it."""
    prior = path.read_text(encoding="utf-8") if path.exists() else ""
    block = f"{START}\n{body.strip()}\n{END}"
    if START in prior or END in prior:
        if prior.count(START) != 1 or prior.count(END) != 1 or prior.index(END) < prior.index(START):
            raise ValueError(f"Check README markers in {path}")
        text = prior.split(START)[0] + block + prior.split(END)[1]
    else:
        text = (prior.rstrip() + "\n\n" if prior else "") + block + "\n"
    if text != prior:
        path.write_text(text, encoding="utf-8")


def links(folder, entries):
    return " · ".join(f"[{label}]({quote(name)})" for label, name in entries
                       if (folder/name).is_file() and (folder/name).stat().st_size)


def plain(value):
    return escape(" ".join(str(value).split())).replace("[", "&#91;").replace("]", "&#93;")


def part_pages(folder, source, data):
    title = navigation.name(data,folder.name)
    record = navigation.Record(folder,source,data)
    norm = folder/"oomp_normalized"
    prefix = "oomp_normalized/"
    pres = prefix+"presentation/"
    cad = prefix+"oomp/"
    human = [f"# {title}", catalogue_pages.NOTICE, "## Summary"]
    if navigation.provisional_label(data):
        human.append("**" + navigation.provisional_label(data) + ". Verify on a sample before use.**")
    if record.status == "Rebuild needed":
        human.append("**Rebuild needed.** The files below are provisional and have not passed the current checks.")
    shortcuts = "[AI notes](README_AI.md) · [Project overview](../../README.md)"
    if record.path:
        shortcuts += " · [Navigation](../../navigation/"+"/".join(record.path)+"/)"
    tech = [f"# {title} · AI notes", f"Part ID `{folder.name}`",
            "[Part overview](README.md) · [Project workflow](../../README_AI.md)"]
    identifiers = board_labels({"id": folder.name})
    line = (f'[{identifiers["short_url"]}]({identifiers["url"]}) · BIP39 **{identifiers["bip39"]}** · '
            f'MD5-6 `{identifiers["md5_6"]}`')
    if identifiers["holder_url"]:
        line += f' · [OOBB holder]({identifiers["holder_url"]})'
        if identifiers["holder_note"]:
            line += "\n\n" + identifiers["holder_note"]
    identity = line
    tech.append(line)
    listing = data.get("webpage_aliexpress") or ""
    if re.fullmatch(r"https://(?:www\.)?aliexpress\.com/item/\d+\.html", listing):
        shortcuts += f" · [AliExpress listing]({listing})"
        tech.append(f"[Exact item]({listing}) · Open in the in-app browser. If it fails to load, pause and ask for help.")
    if source.is_file():
        tech.append(f"Edit the [source definition](../../config/part_details/{folder.name}/working.yaml). "
                    "Preserve taxonomy, evidence and unrelated fields.")
    else:
        tech.append("Check [legacy inputs](../../working_manual.yaml) before editing this part.")
    tech.append(links(folder, [("Populated record", "../../parts_source/"+folder.name+"/working.yaml"),
                               ("Generated record", "working.yaml"), ("Output hashes", prefix+"generated.json")]))
    marker = norm/"definition.sha256"
    if source.is_file() and marker.exists() and marker.read_text().strip() != sha256(source.read_bytes()).hexdigest():
        human.append("**The source changed after generation. Rebuild before using these files.**")
        tech.append("The source hash differs from the build record. Regenerate before relying on the outputs.")
    if data.get("variant"):
        human.append(plain(data["variant"]))
    if (norm/"oomp/interface.step").is_file():
        human.append(plain((data.get("interface") or {}).get("model_note") or
                           "This model shows the board outline and headers only. Verify the mounting pattern and pinout on a sample before use."))
    if not norm.is_dir() and data.get("webpage_aliexpress"):
        human.append("Listing only. Board dimensions, pin assignments and component matches are still open.")
    human.extend([shortcuts, "## Details", identity])
    if record.path:
        human.append(f"PCB outline · {record.size}<br>\n[Part folder](./) · `{folder.name}`")
    if source.is_file() and record.path:
        raw = source.read_text(encoding="utf-8").rstrip()
        fence = "`"*max(3,1+max((len(x) for x in re.findall(r"`+",raw)),default=0))
        human.append(f"<details>\n<summary>Source record</summary>\n\n{fence}yaml\n{raw}\n{fence}\n</details>")
    human.append("## Parts")
    contacts = data.get("contact_map") or {}
    if contacts.get("status") == "accepted":
        order = contacts["order_left_to_right"]
        descriptions = contacts["descriptions"]
        human.append("**Accepted contact order, left to right:** " +
                     " · ".join(" / ".join(map(plain, group)) for group in order) +
                     "\n\n" + "\n".join(f"- **{plain(name)}:** {plain(descriptions[name])}" for group in order for name in group) +
                     "\n\n" + plain(contacts.get("numbering", "")))
    if norm.is_dir():
        human.append(gallery(norm, prefix))
    else:
        previews = []
        for file in sorted(folder.iterdir()):
            if file.is_file() and file.suffix.lower() in {".png",".jpg",".jpeg",".webp",".svg",".gif"}:
                url = quote(file.name)
                caption = plain(file.stem.replace("_"," ")).replace("|","&#124;")
                previews.append((caption, f'<a href="{url}"><img src="{url}" width="245" alt="{caption}"></a>'))
        human.append(grid(previews))
    human.append(links(folder, [("STEP", "true.step"), ("STL", "3dpr.stl"), ("OpenSCAD", "3dpr.scad"),
                                ("Drawing", "working.svg"), ("Package notes", prefix+"README.md")]))
    if not norm.is_dir() and not any(folder.glob("*.step")):
        human.append("No component survey is available yet.")
    human.append("## Assembly")
    human.append("Check the board revision, connectors and clearances on a sample before fitting. " +
                 ("The CAD describes the external interface. Internal wiring remains unverified." if norm.is_dir()
                  else "No assembly instructions have been verified."))
    if record.path:
        tech.append(f"**Catalogue status** · {record.status} · {record.size}")
        tech.append(f"[Taxonomy record](../../navigation/{'/'.join(record.path)}/) · [Local checklist](http://127.0.0.1:5703/breakouts/{folder.name})")
    if norm.is_dir():
        tech.extend(["## Source and build",
                     links(folder, [("Manifest", prefix+"original/source_manifest.yaml"),
                                    ("Original PCB", prefix+"original/working.kicad_pcb"),
                                    ("Converted PCB", prefix+"original_converted/working.kicad_pcb"),
                                    ("OOMP project", cad+"working.kicad_pro"),
                                    ("Matches", cad+"matches.json"), ("Footprint table", cad+"fp-lib-table"),
                                    ("Library licence", cad+"libraries/LICENSE.md")])])
        manifest = norm/"original/source_manifest.yaml"
        if manifest.is_file():
            record = yaml.safe_load(manifest.read_bytes()) or {}
            if record.get("origin"):
                tech.append("Source origin — "+plain(record["origin"])+". "+plain(record.get("scope","")))
        if (folder.parents[1]/"action_generate_breakout.py").is_file():
            tech.append(f"Rebuild from the repository root with `.\\make {folder.name}`.")
        tech.append("## Evidence and checks")
        for key in ("identity_evidence","geometry_evidence","coordinate_system"):
            if data.get(key):
                if isinstance(data[key], dict):
                    tech.extend(f"**{plain(k.replace('_', ' ').capitalize())}** · {plain(v)}"
                                for k,v in data[key].items())
                else:
                    tech.append(plain(data[key]))
        study = data.get("study_review") or {}
        if study.get("evidence"):
            tech.append("### Connector study · " + plain(study["checked"]) + " · " + plain(study["option"]))
            notes = study["evidence"]
            tech.append(plain(notes) if isinstance(notes, str) else
                        "\n".join("- " + plain(note) for note in notes))
            if study.get("uncertainty"):
                tech.append(plain(study["uncertainty"]))
            if data.get("open_questions"):
                tech.append("### Physical checks\n\n" + "\n".join("- " + plain(q) for q in data["open_questions"]))
        for group, keys in (("interface", ("numbering","orientation","row_order","placement")),
                            ("electronics", ("placement_assumption","matching_notes","unknowns"))):
            details = data.get(group) or {}
            tech.append(" ".join(plain(details[k]) for k in keys if details.get(k)))
        review = data.get("listing_review") or {}
        for section, key in (("Seller gallery", "observations"), ("Discrepancies", "conflicts")):
            if review.get(key):
                tech.append(f"### {section}\n\n" + "\n".join("- " + plain(item) for item in review[key]))
        tech.append(links(folder, [("Pin guide", pres+"images/pinout.pdf"),
                                   ("Vector drawing", pres+"images/pinout.svg"),
                                   ("Pin numbers and local pads", pres+"pinout.csv"),
                                   ("Component evidence", pres+"bom.csv"),
                                   ("Board checks", cad+"working.kicad.drc"),
                                   ("Electrical checks", cad+"working.kicad.erc")]))
        pending = [key for key in ("board_revision","measurements","component_review","connections",
                                    "continuity_review","pinout_review","schematic_review","verification")
                   if key in data and not data[key]]
        if pending:
            tech.append("Still open in the source record — " + ", ".join(f"`{k}`" for k in pending) + ".")
    else:
        tech.append("Check dimensions, units and CAD options in the definition. Record measured values and assumptions separately.")
    specimen = data.get("specimen_requirements", {})
    if specimen.get("form"):
        tech.append("### Physical measurements\n\n"
                    f"[Sample form](../../{specimen['form']}) and "
                    "[measurement instructions](../../kicad_agents/RECOVERY.md#measuring-a-specimen)\n\n"
                    + plain(specimen.get("capture","")))
    for previous in data.get("registration_history", []):
        tech.append(f"### Previous registration · {previous['changed']}\n\n"
                    f"[Item {previous['part_number_aliexpress']}]({previous['webpage_aliexpress']}) "
                    f"· {plain(previous['variant'])}\n\n{plain(previous['reason'])} "
                    f"{plain(previous['comparison'])}")
    for name, sections in [("README.md", human), ("README_AI.md", tech)]:
        update(folder/name, "\n\n".join(s for s in sections if s))


def generate(root=ROOT, only=None):
    for path in sorted((root/"parts").glob("*/working.yaml")):
        folder = path.parent
        source = root/"config/part_details"/folder.name/"working.yaml"
        if not source.is_file() and not (folder/"oomp_normalized").is_dir():
            continue
        data = yaml.safe_load((source if source.is_file() else path).read_bytes())
        if only is None or folder.name == only:
            part_pages(folder, source, data)
    boards = navigation.generate(root)
    if boards:
        update(root/"README.md", catalogue_pages.landing(root, boards))
        update(root/"README_AI.md", catalogue_pages.maintenance(boards))
        update(root/"presentation/README.md", catalogue_pages.gallery_page(root, boards))


if __name__ == "__main__":
    generate()
