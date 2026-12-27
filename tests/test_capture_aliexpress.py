import json
from pathlib import Path

from PIL import Image
import pytest
import yaml

import action_capture_aliexpress as capture


@pytest.fixture
def item(tmp_path, monkeypatch):
    monkeypatch.setattr(capture, "ROOT", tmp_path)
    part = "electronic_breakout_test"
    source = tmp_path/"config/part_details"/part
    source.mkdir(parents=True)
    (tmp_path/"parts"/part).mkdir(parents=True)
    url = "https://www.aliexpress.com/item/123.html"
    (source/"working.yaml").write_text(yaml.safe_dump({
        "shortlist_rank": 85,"webpage_aliexpress":url, "part_number_aliexpress":"123",
        "listing_review":{"selected_variant":"2 Way, 12V"}}))
    bundle = tmp_path/"bundle"
    bundle.mkdir()
    asset = bundle/"a.jpg"
    Image.new("RGB", (320,240)).save(asset, format="PNG")
    data = {"assets":[{"id":"a","kind":"image","path":str(asset),
                       "url":"https://ae-pic-a1.aliexpress-media.com/kf/name.jpg?tracking=123"}]}
    manifest = bundle/"manifest.json"
    manifest.write_text(json.dumps(data))
    return dict(url=url, title="Test",seller="Store",variant="2 Way, 12V",options=["2 Way","12V"],
                specs="Test specs",description="",files={"a":["gallery-01","description-02","selected-01"]},
                manifest=str(manifest),private_data="do not store")


def test_capture_keeps_originals_and_versions(item):
    folder = capture.save("85",item)
    record = json.loads((folder/"listing.json").read_bytes())
    assert "private_data" not in record and "tracking" not in str(record)
    assert record["assets"][0]["pixels"] == [320,240]
    assert record["assets"][0]["roles"] == item["files"]["a"]
    assert (folder/"gallery-01.png").read_bytes() == Path(item["manifest"]).with_name("a.jpg").read_bytes()
    assert (folder/"description.txt").read_text().strip() == "gallery-01.png"
    assert (folder/"preview.jpg").is_file()
    assert (folder/"description_panels.jpg").is_file()
    new = capture.save("electronic_breakout_test",dict(item,files={**item["files"],"absent":["manual"]}))
    assert folder != new and (folder/"listing.json").is_file()
    assert json.loads((new/"listing.json").read_bytes())["missing"] == ["manual"]


def test_description_keeps_original_panel_numbers_and_shared_gallery_files():
    shared = dict(file="gallery-09.jpg", roles=["gallery-09","description-08"])
    rear = dict(file="description-11.png", roles=["description-11","description-100"])
    panels = capture.description_panels([rear, shared], ["gallery-04","description-01","description-09"])
    assert panels == [("description-01",None),("description-08",shared),
                      ("description-09",None),("description-11",rear),("description-100",rear)]


@pytest.mark.parametrize("change", [
    dict(url="https://www.aliexpress.com/item/1234.html"),dict(variant="8 Way"),
    dict(options=["2 Way","2V"]),dict(files={"a":["../other"]}),dict(seller=""),
    dict(files={"missing":["gallery-01"]}),dict(files={"a":["description-01"]}),
])
def test_reject_bad_capture(item,change):
    with pytest.raises(ValueError):
        capture.save("85",dict(item,**change))
    assert not list(capture.ROOT.glob("parts/*/web_aliexpress/*"))


def test_explicit_download_needs_a_matching_missing_role_and_filename(item,tmp_path):
    image = tmp_path/"rear.png"
    Image.new("RGB",(800,800)).save(image)
    item.update(missing=["gallery-05","description-03"],
                media_urls={"gallery-05":"https://ae-pic-a1.aliexpress-media.com/kf/rear.png"})
    for role,path in [("gallery-01",image), ("description-03",image), ("gallery-05",Path(item["manifest"]))]:
        with pytest.raises(ValueError):
            capture.save("85",item,downloads=[(role,path)])
    folder = capture.save("85",item,downloads=[("gallery-05",image)])
    assert (folder/"gallery-05.png").read_bytes()==image.read_bytes()
    assert json.loads((folder/"listing.json").read_bytes())["missing"]==["description-03"]
    item["media_urls"]["gallery-05"]="https://example.com/rear.png"
    other = capture.save("85",item,downloads=[("gallery-05",image)])
    assert "gallery-05" in json.loads((other/"listing.json").read_bytes())["missing"]


def test_browser_format_and_identical_missing_url(item,tmp_path):
    image = tmp_path/"rear.webp"
    url = "https://ae-pic-a1.aliexpress-media.com/kf/rear.jpg"
    item.update(missing=["gallery-05","description-03","gallery-06"],
                media_urls={"gallery-05":url,"description-03":url,"gallery-06":url+"_220x220.jpg"})
    Image.new("RGB",(400,400)).save(image,format="PNG")
    with pytest.raises(ValueError,match="format"):
        capture.save("85",item,downloads=[("gallery-05",image)])
    Image.new("RGB",(400,400)).save(image)
    folder = capture.save("85",item,downloads=[("gallery-05",image)])
    record = json.loads((folder/"listing.json").read_bytes())
    assert record["missing"] == ["gallery-06"]
    assert record["assets"][-1]["roles"] == ["gallery-05","description-03"]
    assert (folder/"gallery-05.webp").read_bytes() == image.read_bytes()
    duplicate = image.with_name("rear (2).webp")
    duplicate.write_bytes(image.read_bytes())
    folder = capture.save("85",item,downloads=[("gallery-05",duplicate)])
    assert (folder/"gallery-05.webp").read_bytes() == duplicate.read_bytes()
    for bad in ("rear (0).webp","rear (2) copy.webp","rear1 (2).webp","rear (1).png"):
        copy = image.with_name(bad)
        copy.write_bytes(image.read_bytes())
        with pytest.raises(ValueError, match="filename"):
            capture.save("85",item,downloads=[("gallery-05",copy)])


def test_negotiated_png_and_original_panel_share_a_stem(item, tmp_path):
    url = "https://ae-pic-a1.aliexpress-media.com/kf/front.png"
    item.update(missing=["gallery-02", "description-01"],
                media_urls={"gallery-02": url+"?has_lang=1&ver=2_960x960.png_.avif",
                            "description-01": url})
    gallery, panel = tmp_path/"front.webp", tmp_path/"front.png"
    Image.new("RGB", (240, 240)).save(gallery, format="PNG")
    with pytest.raises(ValueError, match="format"):
        capture.save("85", item, downloads=[("gallery-02", gallery)])
    Image.new("RGB", (240, 240)).save(gallery)
    Image.new("RGB", (640, 640)).save(panel)
    folder = capture.save("85", item, downloads=[("gallery-02", gallery), ("description-01", panel)])
    assert (folder/"gallery-02.webp").read_bytes() == gallery.read_bytes()
    assert (folder/"description-01.png").read_bytes() == panel.read_bytes()
    assert not json.loads((folder/"listing.json").read_bytes())["missing"]


def test_wrong_type_and_unrelated_files(item):
    manifest = Path(item["manifest"])
    data = json.loads(manifest.read_bytes())
    original, = data["assets"]
    path = manifest.with_name("b.pdf")
    path.write_bytes(manifest.with_name("a.jpg").read_bytes())
    data["assets"].append(dict(original,path=str(path),id="b",kind="pdf"))
    manifest.write_text(json.dumps(data))
    folder = capture.save("85",dict(item,files={**item["files"],"b":["manual"]}))
    assert json.loads((folder/"listing.json").read_bytes())["missing"] == ["manual"]
    original["path"] = str(folder/"gallery-01.png")
    manifest.write_text(json.dumps(data))
    with pytest.raises(ValueError,match="No usable gallery"):
        capture.save("85",item)
    assert not (folder/"manual.pdf").exists()


def test_unbuilt_part_and_separate_browser_exports(item):
    (capture.ROOT/"parts/electronic_breakout_test").rmdir()
    extra = capture.ROOT/"large"
    extra.mkdir()
    img = extra/"big.avif"
    Image.new("RGB", (800,800)).save(img, format="PNG")
    manifest = extra/"manifest.json"
    manifest.write_text(json.dumps({"assets":[dict(id="big",kind="image",path=str(img),
        url="https://ae-pic-a1.aliexpress-media.com/kf/large.jpg")]}))
    item.update(extra_manifests=[str(manifest)],manual="https://ae-pic-a1.aliexpress-media.com/kf/guide.pdf",
                missing=["manual"],files={"big":["gallery-01"],"a":["description-01"]})
    from PyPDF2 import PdfWriter
    guide = capture.ROOT/"guide.pdf"
    doc = PdfWriter()
    doc.add_blank_page(width=40,height=40)
    with guide.open("wb") as stream:
        doc.write(stream)
    with pytest.raises(ValueError, match="filename"):
        capture.save("85",item,guide.with_name("other.pdf"))
    folder = capture.save("85",item,guide)
    record = json.loads((folder/"listing.json").read_bytes())
    assert record["missing"] == []
    assert record["assets"][0]["pixels"] == [800,800]
    assert (folder/"manual.pdf").read_bytes()==guide.read_bytes()
    duplicate = guide.with_name("guide (1).pdf")
    duplicate.write_bytes(guide.read_bytes())
    assert (capture.save("85",item,duplicate)/"manual.pdf").read_bytes()==guide.read_bytes()
    with pytest.raises(ValueError, match="filename"):
        capture.save("85",item,guide.with_name("guide (1).txt"))
    assert not (folder.parent.parent/"working.yaml").exists()
