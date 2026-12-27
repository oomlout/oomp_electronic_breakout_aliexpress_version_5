"""Check a measured sample against the current part. Print a candidate for review only."""
import argparse
from datetime import date
from math import dist, isfinite
from pathlib import Path

import yaml
from kicad_agents.hobby_catalogue import EvidenceLoader, text_fields
from part_details import definition_id


def number(x):
    if type(x) not in (float,int) or not isfinite(x) or x <= 0:
        raise ValueError("Provide positive finite measurements in mm")
    return x


def candidate(board, sample):
    sample = dict(sample)
    if type(sample.get("checked")) is date:
        sample["checked"] = sample["checked"].isoformat()
    text_fields(sample,"checked","part","item","option","instrument","orientation","source","uncertainty")
    date.fromisoformat(sample["checked"])
    if (sample["part"] != definition_id(board) or sample["item"] != board["part_number_aliexpress"]
            or sample["option"] != board["listing_review"]["selected_variant"]):
        raise ValueError("Sample does not identify the current part, item and option")
    if sample["units"] != "mm" or sample["origin"] != "front_top_left":
        raise ValueError("Use mm from front top left, X right and Y down")
    w,h,t = (number(sample[k]) for k in ("width","height","thickness"))
    e = number(sample["reading_error"])
    bores = []
    for x,y,d in sample["bores"]:
        if min(number(x),number(y),w-x,h-y) <= number(d)/2+e:
            raise ValueError("Unresolved bore to edge clearance")
        if any(dist((x,y),(u,v)) <= (d+a)/2+2*e for u,v,a in bores):
            raise ValueError("Unresolved bore separation")
        bores.append((x,y,d))
    if len({d for _,_,d in bores})>1:
        raise ValueError("Different diameters require individual cutout review")
    points = sample["contacts"]
    if not isinstance(points,dict) or not points:
        raise ValueError("Provide every contact in front coordinates")
    required = board.get("specimen_requirements", {})
    for field in required.get("dimensions", []):
        number(sample.get(field))
    if "contacts" in required and set(points) != set(required["contacts"]):
        raise ValueError("Check the required physical contact identifiers")
    if "bores" in required and len(bores) != required["bores"]:
        raise ValueError("Check the required mounting bore count")
    seen = []
    for label,(x,y) in points.items():
        if (not isinstance(label,str) or not label.strip() or not e<number(x)<w-e or not e<number(y)<h-e
                or any(dist((x,y),p)<=2*e for p in seen)
                or any(dist((x,y),(u,v))<=d/2+2*e for u,v,d in bores)):
            raise ValueError(f"Check contact {label} and its clearance")
        seen.append((x,y))
    result = dict(breakout_pcb_width=w,breakout_pcb_height=h,thickness_mm=t,
                  mounting_holes=[[round(x-w/2,3),round(h/2-y,3)] for x,y,_ in bores],
                  specimen_review=sample)
    if bores:
        result["hole_diameter_mm"]=bores[0][2]
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("definition",type=Path)
    parser.add_argument("sample",type=Path)
    args=parser.parse_args()
    print(yaml.safe_dump(candidate(*(yaml.load(p.read_bytes(), Loader=EvidenceLoader)
                                    for p in (args.definition,args.sample))),sort_keys=False))
