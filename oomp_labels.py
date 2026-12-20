"""OOMP printed labels. Keep this portable module in sync with oom.lt sources.py."""
from functools import lru_cache
import hashlib
from pathlib import Path
import re
import string


PARTS_REPO = "oomp_electronic_breakout_aliexpress_version_5"
HOLDER_REPO = "oomlout_oobb_part_holder_electronic_breakout_board_version_5"


def link_pdf(path, board, canvas, boxes):
    """Use the same destinations on printed sheet PDFs as on the part page."""
    from io import BytesIO
    from PyPDF2 import PdfReader, PdfWriter
    from PyPDF2.generic import AnnotationBuilder
    labels = board_labels(board)
    reader = PdfReader(BytesIO(path.read_bytes()))
    writer = PdfWriter()
    writer.add_metadata({"/Title":board.get("title") or labels["short_url"]})
    for i, page in enumerate(reader.pages):
        writer.add_page(page)
        w, h = float(page.mediabox.width), float(page.mediabox.height)
        sx, sy = w / canvas[0], h / canvas[1]
        existing = {a.get_object().get("/A", {}).get("/URI") for a in page.get("/Annots", [])}
        for key, (x, y, right, bottom) in boxes.items():
            if labels.get(key) and labels[key] not in existing:
                rect = (x*sx, h-bottom*sy, right*sx, h-y*sy)
                writer.add_annotation(i, AnnotationBuilder.link(rect=rect, url=labels[key]))
    with path.open("wb") as output:
        writer.write(output)


@lru_cache(maxsize=1)
def holder_links():
    import yaml
    return yaml.safe_load((Path(__file__).parent/"config/holder_links.yaml").read_bytes())


def board_labels(record):
    """Shared printable identifiers for the board, independent of the listing variant."""
    identity = record.get("oomp_id") or record["id"]
    digest = digest_for(identity)
    _, words = printed_codes(record)
    from urllib.parse import quote
    holder = holder_links().get(identity, {})
    folder = "oobb_part_holder_" + identity
    if not re.fullmatch(r"[a-z0-9_]+", folder) or not (
            Path(__file__).resolve().parent.parent/HOLDER_REPO/"parts"/folder/"working.yaml").is_file():
        folder = holder.get("folder")
    holder_url = f"https://github.com/oomlout/{HOLDER_REPO}/tree/main/parts/{quote(folder)}" if folder else None
    return dict(url=f"https://github.com/oomlout/{PARTS_REPO}/tree/main/parts/{quote(identity, safe='')}",
                holder_url=holder_url, holder_note=holder.get("note",""), short_url="oom.lt/" + digest[:6],
                bip39=words.replace("_", " "), md5_6=digest[:6].upper())


def digest_for(identity):
    if not isinstance(identity, str) or not identity.strip():
        raise ValueError("A full OOMP identity is required")
    return hashlib.md5(identity.encode("utf-8"), usedforsecurity=False).hexdigest()


def alpha_codes(digest):
    """Return the legacy base36 prefix and the six-character printable code."""
    if not re.fullmatch(r"[0-9a-fA-F]{32}", digest):
        raise ValueError("Expected a full MD5 digest")
    value = int(digest[:6], 16)
    stem = ""
    while value:
        value, digit = divmod(value, 36)
        stem = (string.digits + string.ascii_lowercase)[digit] + stem
    legacy = stem or "0"
    code = legacy
    tail = int(digest[6:], 16)
    while len(code) < 6:
        # Keep raw six-hex-character MD5 aliases distinct.
        alphabet = string.ascii_lowercase
        if re.fullmatch(r"[0-9a-f]{5}", code):
            alphabet = alphabet[6:]
        tail, index = divmod(tail, len(alphabet))
        code += alphabet[index]
    return legacy, code


@lru_cache(maxsize=1)
def word_list():
    path = Path(__file__).resolve().parent
    file = path / "bip_39_wordlist.txt"
    if not file.is_file():
        file = path / "source/bip_39_wordlist.txt"
    words = file.read_text(encoding="ascii").split()
    if len(set(words)) != 2048 or len(words) != 2048:
        raise ValueError("Expected the 2048-word BIP39 English list")
    return words


def printed_codes(record):
    """Use stored entropy when available, including the fourth word of older records."""
    digest = record.get("md5") or digest_for(record.get("oomp_id") or record.get("id"))
    alpha = alpha_codes(digest)[1]
    words = word_list()
    for field in ("bip_39_4_word_underscore", "bip_39_4_word_space", "bip39_4",
                  "bip_39_word_underscore_4", "bip_39_4_word_array",
                  "bip_39_full_underscore", "bip_39_full_array", "bip_39_word_underscore_12",
                  "bip_39_word_underscore_11", "bip_39_word_underscore_10"):
        source = record.get(field)
        if source:
            phrase = source[:4] if isinstance(source, list) else re.split(r"[_\s-]+", source.lower())[:4]
            if len(phrase) != 4 or not all(word in words for word in phrase):
                raise ValueError(f"Invalid four-word label in {field}")
            return alpha, "_".join(phrase)
    entropy = int(digest, 16)
    return alpha, "_".join(words[(entropy >> shift) & 2047] for shift in (117, 106, 95, 84))
