import json
import pytest
import yaml

from kicad_agents import recover_listing as recovery
from kicad_agents import study_queue as queue
from part_details import definition_id, SOURCE


def setup_case(root, revision=False):
    original = "https://www.aliexpress.com/item/123.html"
    item = dict(taxonomy_1="electronic", taxonomy_2="breakout", taxonomy_3="sensor",
                taxonomy_4="colour", taxonomy_5="example_v1", taxonomy_14="aliexpress",
                shortlist_rank=6, title="Board", description="Description", variant="Old",
                identity_evidence="Old photo", listing_review=dict(item="123"),
                part_number_aliexpress="123", webpage_aliexpress=original,
                sources=dict(listing=original, reference="preserve"), open_questions=["Retain"])
    identity = definition_id(item)
    source = root/SOURCE/identity/"working.yaml"
    source.parent.mkdir(parents=True)
    source.write_text(yaml.safe_dump(item))
    (root/"kicad_agents").mkdir()
    (root/"report").mkdir()
    (root/queue.SCOPE).write_text(f"rank,id,webpage_aliexpress\n6,{identity},{original}\n")
    (root/queue.LOG).write_text(json.dumps({identity:dict(status="blocked",rank="6",url=original,
        stage="variant" if revision else "listing", reason="unresolved",needed="photo")}))
    new = dict(old_id=identity,original=original,url="https://www.aliexpress.com/item/456.html",
               option="Blue",checked="2026-12-27",seller="Test",reason="Unreachable",
               comparison="Blue with same markings", evidence="Both faces",conflicts=[])
    if revision:
        new.update(url=original, revision=dict(field="taxonomy_5",before="example_v1",after="example_v2"),
                   title="Corrected",description="V2")
    return new


@pytest.mark.parametrize("revision",[True,False])
def test_re_registration(tmp_path,revision):
    request=setup_case(tmp_path,revision)
    old=request["old_id"]
    capture=tmp_path/"parts"/old/"web_aliexpress"
    capture.mkdir(parents=True)
    (capture/"capture.txt").write_text("old")
    new=recovery.recover(tmp_path,request)
    assert queue.targets(tmp_path)[0]["webpage_aliexpress"]==request["original"]
    assert (new!=old)==revision
    assert recovery.recover(tmp_path,request,True)==new
    b=queue.source(tmp_path,queue.targets(tmp_path)[0]).data
    assert b["registration_history"][0]["listing_review"]["item"]=="123"
    assert b["sources"]==dict(listing=request["url"],reference="preserve")
    assert b["open_questions"]==["Retain"]
    assert (tmp_path/"parts"/new/"web_aliexpress"/"capture.txt").read_text()=="old"
    log=json.loads((tmp_path/queue.LOG).read_bytes())
    assert set(log)=={new} and log[new]["status"]=="pending"
    assert log[new]["history"][0]["url"]==request["original"]
    (tmp_path/queue.RETRIES).write_text("rank,item,logged_at,action\n6,123,then,recheck\n")
    assert queue.retry_plan(tmp_path,queue.targets(tmp_path),log)=={}


def test_rollback(tmp_path,monkeypatch):
    request=setup_case(tmp_path,True)
    original=recovery.replace_file
    def fail(path,data):
        if path==tmp_path/queue.LOG:
            raise OSError("busy")
        original(path,data)
    monkeypatch.setattr(recovery,"replace_file",fail)
    with pytest.raises(OSError):
        recovery.recover(tmp_path,request,True)
    assert queue.source(tmp_path,queue.targets(tmp_path)[0]).data["title"]=="Board"


def test_mismatch_and_collision(tmp_path):
    request=setup_case(tmp_path,True)
    with pytest.raises(ValueError,match="original"):
        recovery.recover(tmp_path,dict(request, original="different"))
    new=recovery.recover(tmp_path,request)
    (tmp_path/"parts"/new).mkdir(parents=True)
    with pytest.raises(ValueError,match="destination"):
        recovery.recover(tmp_path,request,True)
