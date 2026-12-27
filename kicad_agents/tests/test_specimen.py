from datetime import date
import pytest
from kicad_agents.specimen import candidate
from part_details import definition_id


def measured():
    board = dict(taxonomy_1="electronic", taxonomy_2="breakout", taxonomy_3="example",
                 taxonomy_14="aliexpress", part_number_aliexpress="123",
                 listing_review=dict(selected_variant="A"),
                 specimen_requirements=dict(contacts=["J1.1", "J1.2"], bores=2))
    return board, dict(checked=date(2026, 12, 27), part=definition_id(board), item="123",
        option="A", instrument="caliper", orientation="header down", source="specimen A",
        uncertainty="single observation", units="mm", origin="front_top_left",
        width=20, height=30, thickness=1.6, reading_error=0.1,
        bores=[[3, 4, 2], [17, 4, 2]], contacts={"J1.1":[8, 26], "J1.2":[11, 26]})


def test_convert_without_mutation():
    board, sample = measured()
    result = candidate(board, sample)
    assert result["mounting_holes"] == [[-7, 11], [7, 11]]
    assert result["specimen_review"]["checked"] == "2026-12-27"
    assert type(sample["checked"]) is date
    assert "mounting_holes" not in board


@pytest.mark.parametrize("change", [
    dict(item="124"), dict(option="B"), dict(origin="rear"), dict(units="in"),
    dict(bores=[]), dict(bores=[[1, 4, 2], [17, 4, 2]]),
    dict(bores=[[3, 4, 2], [5, 4, 2]]), dict(thickness=float("nan")),
    dict(contacts={"J1.1":[8, 26]}), dict(contacts={"J1.1":[8, 26], "J1.2":[8, 26]}),
    dict(contacts={"J1.1":[3, 4], "J1.2":[11, 26]})])
def test_reject(change):
    board, sample = measured()
    with pytest.raises(ValueError):
        candidate(board, {**sample, **change})


def test_required_clearance():
    board, sample = measured()
    board["specimen_requirements"]["dimensions"] = ["height_above"]
    with pytest.raises(ValueError):
        candidate(board, sample)
    result = candidate(board, dict(sample, height_above=4))
    assert result["specimen_review"]["height_above"] == 4
