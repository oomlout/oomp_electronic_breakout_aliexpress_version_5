import json

import pytest

from kicad_agents.oomp_library import connector_assets, parts_path


def test_unavailable_and_partial_catalogues(tmp_path, monkeypatch):
    monkeypatch.delenv("OOMP_ELECTRONIC_PARTS", raising=False)
    root = tmp_path/"project"
    cad = root/"parts"/"board"/"oomp_normalized"/"oomp"
    cad.mkdir(parents=True)
    name = "electronic_connector_test"
    (cad/"matches.json").write_text(json.dumps([
        {"proposed_oomp_id":name},{"scope":"contact location only","oomp_id":None}]))
    assert parts_path(root) == tmp_path/"oomp_electronic_version_5"/"parts"
    with pytest.raises(ValueError, match="OOMP parts missing"):
        connector_assets(root)
    local = root/"build"/"oomp_connector_check"/"parts"
    files = local/name/"data"/"kicad"
    (files/"machine_solder").mkdir(parents=True)
    (files/(name+".kicad_sym")).write_text("(kicad_symbol_lib)")
    (files/"machine_solder"/(name+".kicad_mod")).write_text("(footprint)")
    assert parts_path(root) == local
    primary = tmp_path/"oomp_electronic_version_5"/"parts"
    other = primary/name/"data"/"kicad"
    (other/"machine_solder").mkdir(parents=True)
    (other/(name+".kicad_sym")).write_text("(kicad_symbol_lib)")
    assert parts_path(root) == local
    (other/"machine_solder"/(name+".kicad_mod")).write_text("(footprint)")
    assert parts_path(root) == primary
    override = tmp_path/"catalogue"/"parts"
    monkeypatch.setenv("OOMP_ELECTRONIC_PARTS", str(override))
    asset = override/name/"data"/"kicad"
    (asset/"machine_solder").mkdir(parents=True)
    (asset/(name+".kicad_sym")).write_text("(kicad_symbol_lib)")
    with pytest.raises(ValueError, match="kicad_mod"):
        connector_assets(root)
    (asset/"machine_solder"/(name+".kicad_mod")).write_text("(footprint)")
    assert connector_assets(root) == {name}
