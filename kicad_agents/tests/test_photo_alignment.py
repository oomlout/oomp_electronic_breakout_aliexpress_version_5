import pytest

from kicad_agents.photo_alignment import compare


def fixture():
    controls = [[0,0],[200,0],[200,100],[0,100]]
    return dict(rear_reflection="y",
        front=dict(image="front",option="blue",corners_px=controls,error_px=1,
                   points_px=dict(A=[20,10],B=[160,20])),
        rear=dict(image="rear",option="blue",corners_px=controls,error_px=2,
                  points_px=dict(A=[20,90],B=[160,80],J=[100,30])))


def test_flip_and_check_unscaled():
    data = fixture()
    result = compare(data)
    assert result["rear_in_front_frame"]["J"] == pytest.approx([.5,.7])
    assert result["absolute_fraction_differences"]["A"] == pytest.approx([0,0])
    assert compare(dict(data,rear_reflection="x"))["absolute_fraction_differences"]["A"] == pytest.approx([.8,.8])


@pytest.mark.parametrize("change", [
    dict(option="red"), dict(image="front"), dict(points_px=dict(A=[15,50])),
    dict(points_px=dict(A=[15,50],B=[17,50])), dict(points_px=dict(A=[0,0],B=[20,30])),
    dict(points_px=dict(A=[50,105],B=[30,40])),
    dict(corners_px=[[0,0],[200,0],[0,100],[200,100]])])
def test_inconsistent_or_ambiguous_evidence(change):
    data = fixture()
    data["rear"].update(change)
    with pytest.raises(ValueError):
        compare(data)
