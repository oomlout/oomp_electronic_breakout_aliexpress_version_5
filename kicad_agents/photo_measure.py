"""Read one photo_metrology block. Work on coordinates, never fetch or modify photographs."""
import argparse
from itertools import combinations
from math import dist, hypot, isfinite
from pathlib import Path

import yaml

from kicad_agents.hobby_catalogue import EvidenceLoader
from kicad_agents.photo_scale import scale, row_check


def positive(v):
    if type(v) not in (int, float) or not isfinite(v) or v <= 0:
        raise ValueError("A positive, finite measurement is required")
    return v


def point(p):
    if (not isinstance(p, (tuple, list)) or len(p) != 2 or
            any(type(n) not in (int,float) or not isfinite(n) for n in p)):
        raise ValueError("Expected a finite coordinate pair")
    return tuple(p)


def straight(view, error):
    # A face-on photo must be axis aligned with square pixels. Use the full
    # span over N-1 observed intervals. Inferred references are checked separately.
    refs = [point(p) for p in view["reference_px"]]
    if view.get("axis") not in ("x", "y") or view.get("straight_on") is not True:
        raise ValueError("Require an aligned straight-on view and a reference axis")
    gaps, drift = row_check(refs, view["axis"])
    if min(gaps) <= 2*error or drift > 2*error:
        raise ValueError("Reference too short or tilted relative to the board axes")
    if ("pitch_mm" in view) == ("span_mm" in view):
        raise ValueError("Specify exactly one documented pitch or component span")
    if "pitch_mm" in view:
        span = positive(view["pitch_mm"])*len(gaps)
        if max(abs(g-sum(gaps)/len(gaps)) for g in gaps) > 4*error:
            raise ValueError("Inconsistent pitch. Check every centre, image scale and perspective")
    else:
        if len(refs) != 2:
            raise ValueError("Supply both endpoints of the independently established span")
        span = positive(view["span_mm"])
    left, top, right, bottom = view["bounds_px"]
    point([left,top])
    point([right,bottom])
    if min(right-left,bottom-top) <= 2*error:
        raise ValueError("PCB bounds are smaller than the observation error")
    factor = span/sum(gaps)
    size = [(right-left)*factor, (bottom-top)*factor]
    _, coords = scale(size, view["bounds_px"], list(view["points_px"].values())+refs, view["face"]=="rear")
    # Propagate the worst observed endpoint displacement through the ratio.
    high = span/(sum(gaps)-2*error)
    uncertainty = [(v+2*error)*high-v*factor for v in (right-left,bottom-top)]
    return size, coords[:-len(refs)], uncertainty, {"mm_per_px":factor, "reference_span_mm":span}


def aligned(view, error):
    """Remove in-plane rotation only. Reject skew instead of correcting perspective."""
    pts = view["points_px"].values()
    if "rotate_cw" in view:
        angle = view["rotate_cw"]
        if "corners_px" in view or type(angle) is not int or angle not in (90,180,270):
            raise ValueError("Use a quarter turn with axis-aligned bounds only")
        l, t, r, b = view["bounds_px"]
        point([l,t])
        point([r,b])
        if l >= r or t >= b:
            raise ValueError("Use increasing raw pixel bounds before rotation")
        # Origin translation cancels out when scale() subtracts the new bounds.
        for _ in range(angle//90):
            pts = [(-y,x) for x,y in pts]
            l, t, r, b = -b, l, -t, r
        return [l,t,r,b], pts
    if "corners_px" not in view:
        return view["bounds_px"], pts
    if "bounds_px" in view:
        raise ValueError("Give corners or bounds, never both")
    a, b, c, d = [point(p) for p in view["corners_px"]]
    length = dist(a, b)
    if length <= 2*error:
        raise ValueError("Top edge too short")
    ux, uy = (b[0]-a[0])/length, (b[1]-a[1])/length

    def rotate(p):
        x, y = p[0]-a[0], p[1]-a[1]
        return x*ux+y*uy, y*ux-x*uy

    (cx, cy), (dx, dy) = rotate(c), rotate(d)
    if max(abs(cx-length), abs(dx), abs(cy-dy)) > 2*error or min(cy,dy) <= 2*error:
        raise ValueError("Skewed or reversed corners. Require a face-on rectangle")
    return [dx/2, 0, (length+cx)/2, (cy+dy)/2], list(map(rotate, pts))


def dimensioned(view, error):
    """Check two stated PCB dimensions against a face-on view before scaling."""
    if view.get("straight_on") is not True or any(
            k in view for k in ("plane", "pitch_mm", "span_mm", "axis", "reference_px")):
        raise ValueError("Use only bare PCB dimensions on a straight-on view")
    size = [positive(n) for n in point(view["size_mm"])]
    bounds, pts = aligned(view, error)
    l, t, r, b = bounds
    point([l, t])
    point([r, b])
    spans = [r-l, b-t]
    if min(spans) <= 2*error:
        raise ValueError("PCB bounds are smaller than the observation error")
    # Each edge can move by error_px. The two intervals of plausible
    # square-pixel scales must overlap, even when using separate X/Y scales.
    low = [d/(s+2*error) for d, s in zip(size, spans)]
    high = [d/(s-2*error) for d, s in zip(size, spans)]
    if max(low) > min(high):
        raise ValueError("Aspect mismatch. Check variant, bare edges, dimensions and perspective")
    factors, coords = scale(size, bounds, pts, view["face"] == "rear")
    return size, coords, [2*error*f for f in high], {"xy_mm_per_px": list(factors)}


def edge_frame(plane, error):
    """Intersect observed straight sides of a known rectangular bounding box."""
    import numpy as np
    samples = plane["edge_samples_px"]
    if "px" in plane or set(samples) != {"top", "right", "bottom", "left"}:
        raise ValueError("Supply four named edges instead of corner controls")
    w, h = map(positive, point(plane["mm"][2]))
    if plane["mm"] != [[0,0],[w,0],[w,h],[0,h]]:
        raise ValueError("Use the stated bare PCB bounding rectangle in mm")
    lines, edges = [], []
    for name in ("top", "right", "bottom", "left"):
        pts = np.array([point(p) for p in samples[name]], dtype=float)
        if len(pts) < 3:
            raise ValueError(f"Observe at least three separated points on the {name} edge")
        center = pts.mean(axis=0)
        # Orthogonal regression handles vertical and tilted edges identically.
        _, _, (axis, normal) = np.linalg.svd(pts-center, full_matrices=False)
        if max(abs((pts-center) @ normal)) > error:
            raise ValueError(f"Nonlinear or inconsistent {name} edge")
        if min(np.diff(sorted((pts-center) @ axis))) <= 2*error:
            raise ValueError(f"Separate the {name} observations")
        lines.append(np.r_[normal, -normal @ center])
        edges.append(pts)
    corners = []
    for i, line in enumerate(lines):
        x,y,z = np.cross(lines[i-1], line)
        if abs(z) < .5:
            raise ValueError("Adjacent edges too nearly parallel for a reliable intersection")
        corners.append([float(x/z), float(y/z)])
    for i, pts in enumerate(edges):
        start = np.array(corners[i])
        direction = corners[(i+1)%4] - start
        length = np.linalg.norm(direction)
        if length <= 8*error:
            raise ValueError("Edge too short for the indicated uncertainty")
        t = (pts-start) @ direction / length**2
        if min(t) < -error/length or max(t) > 1+error/length or min(t) > .2 or max(t) < .8:
            raise ValueError("Observe both ends of each straight side. Avoid extrapolating hidden edges")
    return corners


def plane_projector(plane):
    """Build a four-control map. The caller must still test registration."""
    import numpy as np

    def basis(points):
        a,b,c,d = [point(p) for p in points]
        if len({a,b,c,d}) != 4:
            raise ValueError("Repeated plane controls")
        edges = [(q[0]-p[0],q[1]-p[1]) for p,q in zip([a,b,c,d],[b,c,d,a])]
        if any(x*v-y*u <= 0 for (x,y),(u,v) in zip(edges,edges[1:]+edges[:1])):
            raise ValueError("Use four convex clockwise controls in image orientation")
        matrix = np.array([[*p,1] for p in (a,b,c)],dtype=float).T
        if np.linalg.cond(matrix) > 1e9:
            raise ValueError("Ill-conditioned controls")
        return matrix * np.linalg.solve(matrix, [*d,1])

    transform = basis(plane["mm"]) @ np.linalg.inv(basis(plane["px"]))
    center = np.mean(plane["px"], axis=0)
    transform /= float(transform[2] @ [*center,1])
    def project(p):
        x,y,w = transform @ [*point(p),1]
        if w <= 1e-6 or not all(map(isfinite,(x,y,w))):
            raise ValueError("Invalid perspective or point beyond the projective horizon")
        return float(x/w),float(y/w)
    return project


def check_shared_via(board, axis):
    """Recompute a held-out via from a second face before trusting a copied check_mm."""
    front = board["geometry_evidence"]["front_reference"]
    rear, = board["photo_metrology"]["views"]
    plane = rear["plane"]
    if (axis not in ("x","y") or rear["face"] != "rear" or not front["image"].strip()
            or front["image"] == rear["image"] or front["corners_px"] == plane["px"]):
        raise ValueError("Use distinct front and rear photos and specify the reflected coordinate")
    w, h = positive(board["breakout_pcb_width"]), positive(board["breakout_pcb_height"])
    rectangle = [[0,0],[w,0],[w,h],[0,h]]
    if front["corners_mm"] != rectangle or plane["mm"] != rectangle:
        raise ValueError("Use the same bare PCB rectangle on both faces")
    via = point(front["via_px"])
    error = positive(front.get("error_px", rear["error_px"]))
    if any(dist(via,point(c)) <= 2*error for c in front["corners_px"]):
        raise ValueError("Front via must be separate from corner controls")
    project = plane_projector(dict(px=front["corners_px"], mm=rectangle))
    x,y = project(via)
    if not (0 < x < w and 0 < y < h):
        raise ValueError("Front via is outside the board")
    expected = (w-x,y) if axis == "x" else (x,h-y)
    # The stored coordinates may be rounded to hundredths of a millimetre.
    for key, actual, stored in (("via_mm",(x,y),front["via_mm"]), ("check_mm",expected,plane["check_mm"])):
        if dist(actual,point(stored)) > .008:
            raise ValueError(f"Recheck {key} and reflection. Projected {actual[0]:.3f}, {actual[1]:.3f} mm")
    residual = dist(expected, plane_projector(plane)(plane["check_px"]))
    if residual > positive(plane["max_error_mm"]):
        raise ValueError(f"Unrounded shared via check failed by {residual:.3f} mm")
    return residual


def paired_check(view, project, error):
    """Transfer one via to a three-corner front view. Reserve a second for testing."""
    plane = view["plane"]
    front = plane["paired_front"]
    if (view["face"] != "rear" or not front["image"].strip() or front["image"] == view["image"]
            or front["option"] != view["option"] or front["reflect"] not in ("x","y")
            or any(k in plane for k in ("check_mm","check_span_px","check_span_mm","edge_samples_px"))):
        raise ValueError("Use two distinct faces of the same option and one held-out check")
    w,h = map(positive,point(plane["mm"][2]))
    if plane["mm"] != [[0,0],[w,0],[w,h],[0,h]] or view["bounds_px"] != plane["px"]:
        raise ValueError("A paired fit requires all four bare rear corners")
    def reflect(p):
        x,y = p
        if not (0 < x < w and 0 < y < h):
            raise ValueError("Shared feature outside the board")
        return (w-x,y) if front["reflect"]=="x" else (x,h-y)
    i = front["replaced_corner"]
    if type(i) is not int or i not in range(4):
        raise ValueError("Identify the replaced front corner by index 0 to 3")
    anchor = point(plane["transfer_px"])
    check = point(plane["check_px"])
    controls = list(map(point,front["controls_px"]))
    if len(controls) != 4:
        raise ValueError("Supply three front corners and the transfer feature")
    front_check = point(front["check_px"])
    for pts, allowance in (([*map(point,plane["px"]),anchor,check],error),
                           ([*controls,front_check],positive(front["error_px"]))):
        if any(dist(a,b)<=2*allowance for a,b in combinations(pts,2)):
            raise ValueError("Separate both shared features from each other and all controls")
    mm = list(plane["mm"])
    mm[i] = reflect(project(anchor))
    front_map = plane_projector(dict(px=controls,mm=mm))
    return reflect(front_map(front_check))


def perspective(view, error):
    """Fit a planar map using four known correspondences, test a fifth independently."""
    plane = view["plane"]
    calibration = {}
    if "edge_samples_px" in plane:
        if "bounds_px" in view:
            raise ValueError("Edge intersections already define the bounding rectangle")
        corners = edge_frame(plane, error)
        plane = dict(plane, px=corners)
        view = dict(view, bounds_px=corners)
        calibration["virtual_corners_px"] = corners
    if any(k in view for k in ("pitch_mm","span_mm","reference_px","straight_on")):
        raise ValueError("Use a single calibration method per view")
    raw_project = plane_projector(plane)
    # Reused corners must stay on their exact edges when the two ends
    # project a few floating-point units apart. Never clip other points.
    targets = dict(zip(map(point, plane["px"]), map(point, plane["mm"])))
    if any(dist(raw_project(p), q) > 1e-8 for p, q in targets.items()):
        raise ValueError("Inaccurate projection of a plane control")

    def project(p):
        p = point(p)
        return targets[p] if p in targets else raw_project(p)

    if "paired_front" in plane:
        expected = paired_check(view, project, error)
        plane = dict(plane, check_mm=expected)
        calibration["paired_prediction_mm"] = list(expected)
    if "check_span_mm" in plane:
        if "check_mm" in plane or "check_px" in plane:
            raise ValueError("Use one independent check per plane")
        a, b = map(point, plane["check_span_px"])
        if dist(a,b) <= 2*error:
            raise ValueError("Independent check span too short")
        checks = [a, b]
        residual = abs(dist(project(a), project(b)) - positive(plane["check_span_mm"]))
    else:
        if "check_span_px" in plane:
            raise ValueError("Supply the independent span in mm")
        checks = [point(plane["check_px"])]
        residual = dist(project(checks[0]),point(plane["check_mm"]))
    controls = list(plane["px"])
    for samples in plane.get("edge_samples_px", {}).values():
        controls.extend(samples)
    if any(dist(check,p) <= 2*error for check in checks for p in controls):
        raise ValueError("Use an independent check point away from the controls")
    if residual > positive(plane["max_error_mm"]):
        raise ValueError(f"Independent perspective check failed by {residual:.3f} mm")
    # Each extent is a visible edge point: left, top, right, bottom.
    l,t,r,b = [project(p) for p in view["bounds_px"]]
    box = [l[0],t[1],r[0],b[1]]
    size = [r[0]-l[0],b[1]-t[1]]
    pts = [point(p) for p in view["points_px"].values()]
    if min(size) <= 0:
        raise ValueError("Invalid left/top/right/bottom extents")
    controls = [l,t,r,b,*plane["mm"],*map(project,checks)]
    if "check_mm" in plane:
        controls.append(plane["check_mm"])
    if any(not (box[0]-residual-1e-6 <= x <= box[2]+residual+1e-6 and
                box[1]-residual-1e-6 <= y <= box[3]+residual+1e-6)
           for x,y in controls):
        raise ValueError("Controls or extent points outside projected PCB")
    _, coords = scale(size, box, [project(p) for p in pts], view["face"]=="rear")
    sample = [*pts, *map(point,view["bounds_px"]),*checks]
    jitter = max(dist(project((u,v)),project((u+i,v+j))) for u,v in sample
                 for i in (-error,error) for j in (-error,error))
    calibration["check_residual_mm"] = residual
    return size, coords, [2*(jitter+residual)]*2, calibration


def observed_views(data):
    """Expose contacts seen only on the three-corner face without copying fitted mm."""
    for view in data["views"]:
        yield view  # validate the rear fit and held-out check first
        plane = view.get("plane", {})
        front = plane.get("paired_front", {})
        if "points_px" not in front:
            if "rows" in front:
                raise ValueError("Front rows need named front observations")
            continue
        if front["reflect"] != "x":
            raise ValueError("Align the same top edge and reflect X to measure front contacts")
        project = plane_projector(plane)
        def mirrored(pixel):
            x, y = project(pixel)
            return [plane["mm"][2][0]-x, y]
        index = front["replaced_corner"]
        mm = list(plane["mm"])
        mm[index] = mirrored(plane["transfer_px"])
        controls = front["controls_px"]
        # For each extent choose a surviving corner, never the transferred hole.
        edges = [controls[k if k != index else (k-1)%4] for k in range(4)]
        yield dict(image=front["image"], option=front["option"], source=view["source"],
                   face="front", error_px=front["error_px"], bounds_px=edges,
                   points_px=front["points_px"], rows=front.get("rows", {}),
                   plane=dict(px=controls, mm=mm, check_px=front["check_px"],
                              check_mm=mirrored(plane["check_px"]), max_error_mm=plane["max_error_mm"]))


def affine_rear(view, error):
    return _affine_opposite(view, error, "rear", "front")


def affine_front(view, error):
    return _affine_opposite(view, error, "front", "rear")


def _affine_opposite(view, error, face, opposite):
    """Local weak-perspective fit from three corners and a shared through feature."""
    import numpy as np
    fit = view["affine_"+face]
    other = fit[opposite]
    if (view["face"]!=face or not other["image"].strip() or other["image"]==view["image"]
            or other["option"]!=view["option"] or any(k in view for k in
                ("plane","bounds_px","registration","pitch_mm","span_mm","reference_px",
                 "size_mm","straight_on","corners_px","rotate_cw","affine_"+opposite))):
        raise ValueError(f"Use one distinct {opposite} reference for the same option")
    w,h = map(positive,point(fit["size_mm"]))
    corners = [[0,0],[w,0],[w,h],[0,h]]
    reference = plane_projector(dict(px=other["corners_px"], mm=corners))
    hidden = fit["hidden_corner"]
    if type(hidden)!=int or hidden not in range(4):
        raise ValueError(f"Identify the hidden {face} corner by index 0 to 3")
    valid = [c for i,c in enumerate(corners) if i!=hidden]
    visible = list(map(point,fit["visible_corners_px"]))
    if len(visible)!=3:
        raise ValueError(f"Three visible {face} corners required")
    a,b,c = visible
    if (b[0]-a[0])*(c[1]-a[1]) <= (b[1]-a[1])*(c[0]-a[0]):
        raise ValueError(f"Provide the visible {face} corners in clockwise order")
    if not isinstance(fit["checks"],list) or not fit["checks"]:
        raise ValueError("Keep at least one separate through feature for testing")
    names = [fit["transfer"],*fit["checks"]]
    if len(set(names))!=len(names) or not all(isinstance(k,str) and k.strip() for k in names):
        raise ValueError("Keep at least one separate through feature for testing")
    other_error = positive(other["error_px"])
    for panel,controls,allowance in ((other,other["corners_px"],other_error),(fit,visible,error)):
        pixels = [*controls,*(panel["vias_px"][k] for k in names)]
        if any(dist(point(a),point(b))<=2*allowance for a,b in combinations(pixels,2)):
            raise ValueError("Separate the through features and the controls on both faces")
    target = []
    for name in names:
        x,y = reference(other["vias_px"][name])
        if not (0<x<w and 0<y<h):
            raise ValueError(f"Shared via outside the {opposite} outline")
        target.append((w-x,y))
    observed = [point(fit["vias_px"][key]) for key in names]
    # Four observations constrain six affine parameters. No missing corner
    # enters the fit. This is unsuitable for strongly converging edges.
    source = np.array([[*p,1] for p in [*visible,observed[0]]])
    matrix,_,rank,_ = np.linalg.lstsq(source,np.array([*valid,target[0]]),rcond=None)
    if rank!=3 or np.linalg.cond(matrix[:2])>3 or np.linalg.det(matrix[:2])<=0:
        raise ValueError(f"Poorly conditioned {face} plane")
    def project(p):
        return tuple(map(float,np.array([*point(p),1]) @ matrix))
    controls = [dist(project(p),q) for p,q in zip([*visible,observed[0]],[*valid,target[0]])]
    checks = {k:dist(project(p),q) for k,p,q in zip(names[1:],observed[1:],target[1:])}
    edges = fit["edge_checks_px"]
    if set(edges)!={"left","top","right","bottom"}:
        raise ValueError("Check all four exposed edge segments")
    edge_errors = {}
    used = [*visible,*observed]
    for key,index,extent in (("left",0,0),("top",1,0),("right",0,w),("bottom",1,h)):
        p = point(edges[key])
        if any(dist(p,v)<=2*error for v in used):
            raise ValueError("Check edges away from the controls")
        used.append(p)
        xy = project(p)
        if not 0<=xy[1-index]<=(w,h)[1-index]:
            raise ValueError("Check the actual edge segment")
        edge_errors[key] = abs(xy[index]-extent)
    residual = max(*controls,*checks.values(),*edge_errors.values())
    if residual>positive(fit["max_error_mm"]):
        raise ValueError(f"{face.title()} affine check failed by {residual:.3f} mm")
    # Limit use to the observed corner triangle and a narrow margin.
    support = np.linalg.inv(source[:3])
    samples = [*view["points_px"].values(),*observed]
    if any(min(np.array([*point(p),1]) @ support)<-.12 for p in samples):
        raise ValueError("Contact or via too far outside the observed triangle")
    _,coords = scale([w,h],[0,0,w,h],[project(p) for p in view["points_px"].values()],face=="rear")
    def jitter(fn,pts,e):
        return max(dist(fn((x,y)),fn((x+i,y+j))) for x,y in pts for i in (-e,e) for j in (-e,e))
    uncertainty = 2*(jitter(project,visible,error)+jitter(reference,other["corners_px"],other_error)+residual)
    return [w,h],coords,[uncertainty]*2,dict(control_errors_mm=controls,held_out_errors_mm=checks,
        edge_errors_mm=edge_errors,check_residual_mm=residual)


def registered_face(view, error, reports, reference_view):
    """Register one opposite face using four shared landmarks in its own image order."""
    fit = view["registration"]
    reverse = view["face"] == "rear"
    reference_face = "front" if reverse else "rear"
    if (not reports or reports[-1]["image"] != fit.get(reference_face) or view["face"] in fit
            or reports[-1]["method"] != "perspective" or reports[-1]["face"] != reference_face
            or any(k in view for k in ("plane","bounds_px","pitch_mm","span_mm","reference_px",
                                       "size_mm","straight_on","corners_px","rotate_cw"))):
        raise ValueError(f"Register against the preceding checked {reference_face} plane without another scale")
    reference = reports[-1]
    controls, checks = fit["controls"], fit["checks"]
    if (not isinstance(controls,list) or len(controls)!=4 or not isinstance(checks,list)
            or len(checks)<2 or len(set(controls+checks)) != len(controls+checks)):
        raise ValueError("Use four separate controls and at least two held-out landmarks")
    for coords in (view["points_px"],reference["points_mm"]):
        if any(p not in coords for p in controls+checks):
            raise ValueError("Identify each registration landmark on both faces")
    points = view["points_px"]
    for panel, allowance in ((view,error),(reference_view,positive(reference_view["error_px"]))):
        pixels = panel["points_px"]
        if any(dist(pixels[a],pixels[b])<=2*allowance for a,b in combinations(controls+checks,2)):
            raise ValueError(f"Separate {panel['face']} controls and checks by more than the reading allowance")
    w,h = reference["size_mm"]
    # All report points are front-facing. A rear image needs its own
    # clockwise targets for projection, then one reflection on output.
    def target(k):
        x,y = reference["points_mm"][k]
        return (w-x if reverse else x, y)
    project = plane_projector(dict(px=[points[k] for k in controls],
                                  mm=[target(k) for k in controls]))
    residuals = {p:dist(project(points[p]),target(p)) for p in checks}
    residual = max(residuals.values())
    if residual>positive(fit["max_error_mm"]):
        raise ValueError(f"{view['face'].title()} registration failed by {residual:.3f} mm")
    # A corner used as a control already has an exact reference value.
    # Verify the solve, then avoid re-projecting a zero to e.g. -1e-14.
    if any(dist(project(points[k]),target(k)) > 1e-8 for k in controls):
        raise ValueError("Inaccurate registration at a control point")
    xy = [target(k) if k in controls else project(p) for k,p in points.items()]
    _,coords = scale([w,h],[0,0,w,h],xy,reverse)
    jitter = max(dist(project((u,v)),project((u+i,v+j))) for u,v in points.values()
                 for i in (-error,error) for j in (-error,error))
    return [w,h],coords,[a+2*jitter+residual for a in reference["reading_error_mm"]],dict(
        transferred_controls=controls, held_out_errors_mm=residuals, check_residual_mm=residual)


def candidate_pitch(reference):
    """Check the local footprint itself. Its pitch is a hypothesis about this PCB."""
    from kicad_agents.component_candidates import candidates
    from kicad_agents.oomp_library import parts_path
    root = Path(__file__).resolve().parents[1]
    part = reference["oomp"]
    pitch = positive(reference["pitch_mm"])
    if not isinstance(part, str) or not part:
        raise ValueError("Supply a candidate connector")
    match = next(candidates(parts_path(root), root, [], pitch=pitch, rows=1, exact=part), None)
    if not match or match[1]["pitch_mm"] != pitch:
        raise ValueError(f"Check single-row candidate footprint, pitch and OOMP library for {part}")
    return match[1]["pads"]


def dip4_footprint(reference):
    """Require local through-hole pins in canonical DIP order, including row span."""
    import re
    from kicad_agents.oomp_library import parts_path
    part = reference["oomp"]
    if (not re.fullmatch(r"electronic_ic_[a-z0-9_]+_dip_4_[a-z0-9_]+",part)
            or "cross_check" in reference):
        raise ValueError("Select one DIP-4 candidate for the repeated footprint check")
    root = parts_path(Path(__file__).resolve().parents[1])
    source = root/part/"data/kicad/machine_solder"/(part+".kicad_mod")
    if not source.is_file():
        raise ValueError("Missing DIP-4 machine footprint")
    text = source.read_text("utf-8")
    pads = re.findall(r'\(pad "(\d+)" thru_hole \w+\s+\(at ([-.\d]+) ([-.\d]+)',text)
    pitch, span = map(positive,(reference["pitch_mm"],reference["dip4_span_mm"]))
    if (text.count("(pad ")!=4 or len(pads)!=4 or span<=pitch
            or {i:(float(x),float(y)) for i,x,y in pads} !=
               {"1":(0,0),"2":(0,pitch),"3":(span,pitch),"4":(span,0)}):
        raise ValueError("Check DIP-4 pin order, pitch and span against the local footprint")


def dip4_view(view, reference, error):
    """Use one long span and reserve every other lead pair for independent checks."""
    if (view["face"]!="front" or view.get("straight_on") is not True
            or set(view)-{"image","source","face","option","straight_on","error_px",
                           "bounds_px","rotate_cw","points_px","rows","dip4_groups"}):
        raise ValueError("Use an aligned component face for repeated DIP-4 observations")
    bounds, coords = aligned(view, error)
    points = dict(zip(view["points_px"],coords))
    groups = view["dip4_groups"]
    if (not isinstance(groups,list) or len(groups)<2
            or any(not isinstance(g,list) or len(g)!=4 for g in groups)):
        raise ValueError("Observe all four lands on at least two separate packages")
    names = [name for group in groups for name in group]
    if (len(set(names))!=len(names) or not set(names)<=points.keys()
            or any(dist(points[a],points[b])<=4*error for a,b in combinations(names,2))):
        raise ValueError("Require separate and resolved DIP-4 lands")
    span,pitch = reference["dip4_span_mm"],reference["pitch_mm"]
    refs = [points[groups[0][i]] for i in (0,3)]
    size,coords,reading,cal = straight(dict(face="front",straight_on=True,bounds_px=bounds,
        axis="x",span_mm=span,reference_px=refs,points_px=points),error)
    factor = cal["mm_per_px"]
    residuals = {}
    for group in groups:
        origin = points[group[0]]
        for name, offset in zip(group,((0,0),(0,pitch),(span,pitch),(span,0))):
            xy = tuple((v-base)*factor for v,base in zip(points[name],origin))
            residuals[name] = dist(xy,offset)
    limit = min(2*error*factor, .15*pitch)
    if max(residuals.values())>limit or max(
            dist(points[a[0]],points[b[0]])*factor for a,b in combinations(groups,2)) < size[1]/3:
        raise ValueError("Check DIP-4 orientation, separation, pitch or row span")
    cal.update(dip4_errors_mm=residuals,reference_lands=groups[0])
    return size,coords,reading,cal


def provisional_view(view, reference, count):
    """Scale from named, visible board-plane centres in component-side order."""
    if (view.get("straight_on") is not True or view.get("axis") not in ("x", "y")
            or any(k in view for k in ("reference_px", "size_mm", "plane", "pitch_mm",
                                      "span_mm", "registration", "affine_rear", "affine_front"))):
        raise ValueError("Use only named pitch points on a straight-on face for provisional scale")
    keys = view["pitch_points"]
    if (not isinstance(keys, list) or len(keys) != count or count < 3
            or len(set(keys)) != count or not set(keys) <= view["points_px"].keys()):
        raise ValueError("Identify every candidate pad in order with at least three distinct observations")
    error = positive(view["error_px"])
    bounds, coords = aligned(view, error)
    points = dict(zip(view["points_px"], coords))
    refs = [points[key] for key in keys]
    if view["face"] == "rear" and view["axis"] == "x":
        refs.reverse()
    gaps, drift = row_check(refs, view["axis"])
    mean = sum(gaps)/len(gaps)
    # An individually plausible gap can still hide curvature or gradual perspective.
    a = int(view["axis"] == "y")
    residual = max(abs(p[a]-refs[0][a]-i*mean) for i,p in enumerate(refs))
    if (mean <= 4*error or residual > 2*error or drift > 2*error
            or max(abs(g-mean) for g in gaps) > min(2*error, .15*mean)):
        raise ValueError("Provisional pitch unresolved, irregular or skewed. Check all centres")
    return dict(view, reference_px=refs, pitch_mm=reference["pitch_mm"],
                bounds_px=bounds, points_px=points)


def paired_bounds(view, previous, reports):
    """Transfer a provisional scale via the bare outline, reserving shared landmarks."""
    fit = view["paired_bounds"]
    angled = "edge_samples_px" in view
    repeat = fit.get("same_face", False)
    if type(repeat) is not bool:
        raise ValueError("same_face must be a boolean")
    if repeat and (not angled or view["face"] != "front"):
        raise ValueError("Same-face registration needs a second angled component view")
    allowed = {"edge_samples_px"} if angled else {"straight_on","bounds_px"}
    if (not reports or reports[-1]["method"] != "straight"
            or not reports[-1]["calibration"].get("provisional")
            or reports[-1]["image"] != fit["image"] or (previous["face"] == view["face"]) != repeat
            or (not angled and view.get("straight_on") is not True)
            or set(view)-allowed-{"image","option","source","face","error_px","points_px",
                                   "rows","paired_bounds"}):
        raise ValueError("Pair the requested face immediately after its provisional reference")
    base = reports[-1]
    error = positive(view["error_px"])
    w,h = base["size_mm"]
    pixels = list(view["points_px"].values())
    calibration = {}
    if angled:
        plane = dict(mm=[[0,0],[w,0],[w,h],[0,h]],edge_samples_px=view["edge_samples_px"])
        corners = edge_frame(plane,error)
        project = plane_projector(dict(plane,px=corners))
        _,coords = scale([w,h],[0,0,w,h],list(map(project,pixels)),view["face"]=="rear")
        jitter = max(dist(project((x,y)),project((x+i,y+j))) for x,y in [*pixels,*corners]
                     for i in (-error,error) for j in (-error,error))
        sx = sy = jitter/error
        calibration["virtual_corners_px"] = corners
    else:
        (sx,sy),coords = scale([w,h],view["bounds_px"],pixels,view["face"]=="rear")
    source_error = previous["error_px"]*base["calibration"]["mm_per_px"]
    drift = error*max(sx,sy)+source_error
    if not angled and abs(sx-sy)/min(sx,sy) > min(.03,2*drift*(1/w+1/h)):
        raise ValueError("Bare aspect ratios disagree across paired faces")
    checks = fit["checks"]
    positions = dict(zip(view["points_px"],coords))
    if (not isinstance(checks,list) or len(set(checks))!=len(checks) or len(checks)<(4 if angled else 3)
            or not set(checks) <= (positions.keys() & base["points_mm"].keys())):
        raise ValueError("Use three shared landmarks for straight views or four for angled views")
    if repeat and (set(checks) != set(positions) or set(checks) != set(base["points_mm"])):
        raise ValueError("Reobserve and compare every named point on both component views")
    if angled:
        edges = [p for side in plane["edge_samples_px"].values() for p in side]
        if any(dist(view["points_px"][key],p)<=2*error for key in checks for p in [*edges,*corners]):
            raise ValueError("Reserve distinct landmarks away from the edge controls")
    for points in (positions,base["points_mm"]):
        if any(dist(points[a],points[b]) <= 2*drift for a,b in combinations(checks,2)):
            raise ValueError("Separate the paired face landmarks")
        if any(max(points[p][i] for p in checks)-min(points[p][i] for p in checks)<d/3
               for i,d in enumerate((w,h))):
            raise ValueError("Spread the checks across both board axes")
        if angled and len({(points[p][0] > w/2, points[p][1] > h/2) for p in checks}) != 4:
            raise ValueError("Check all four quadrants of the projected face")
    errors = {p:dist(positions[p],base["points_mm"][p]) for p in checks}
    residual = max(errors.values())
    if residual > min(positive(fit["max_error_mm"]),2*drift):
        raise ValueError(f"Paired face landmark mismatch of {residual:.3f} mm")
    reading = [v+residual+2*error*s for v,s in zip(base["reading_error_mm"],(sx,sy))]
    return [w,h],coords,reading,dict(calibration,transferred_from=base["image"],held_out_errors_mm=errors,
                                     pitch_points=base["calibration"]["pitch_points"])


def aspect_pair(view, reference, count):
    """Use a perpendicular front for aspect and an oblique rear for provisional pitch."""
    fit = view["aspect_pair"]
    front = fit["front"]
    if (view["face"] != "rear" or fit["reflect"] not in ("x","y")
            or set(view)-{"image","option","source","face","error_px","points_px","rows",
                          "axis","pitch_points","aspect_pair"}
            or "cross_check" in reference or front["straight_on"] is not True
            or front["option"] != view["option"] or not front["image"].strip()
            or front["image"] == view["image"]):
        raise ValueError("Use a separate straight-on front and one rear reflection for the same option")
    left,top,right,bottom = front["bounds_px"]
    w,h = right-left,bottom-top
    err,e = positive(view["error_px"]),positive(front["error_px"])
    if min(w,h) <= 20*e:
        raise ValueError("Resolve both front dimensions")
    # Use only the bare corners for the fit. Hold the other observations out.
    bores = front["bores_px"]
    joints = front.get("through_joints_px", {})
    landmarks = set(bores) | set(joints)
    if (len(bores)<(2 if joints else 4) or set(bores).intersection(joints)
            or landmarks.intersection(view["pitch_points"])
            or not landmarks<=view["points_px"].keys()):
        raise ValueError("Keep shared bores and joints separate from the pitch row")
    centres = {}
    for key,box in bores.items():
        l,t,r,b = box
        if (not left<l<r<right or not top<t<b<bottom or min(r-l,b-t)<10*e
                or abs((r-l)-(b-t))>2*e):
            raise ValueError("Use resolved round inner openings for the straight-on aspect check")
        centres[key] = ((l+r)/2-left,(t+b)/2-top)
    if joints:
        if len(bores)!=2 or dist(*centres.values())<min(w,h)/2:
            raise ValueError("Reserve two well separated round bores for a joint check")
        quadrants = [(x>left+w/2,y>top+h/2) for x,y in joints.values()]
        if (len(set(quadrants))!=4 or min(map(quadrants.count, quadrants))<2
                or any(not (left+e<x<right-e and top+e<y<bottom-e) for x,y in joints.values())):
            raise ValueError("Measure at least two exposed through joints in each quadrant")
        centres.update({k:(x-left,y-top) for k,(x,y) in joints.items()})
        if any(dist(centres[a],centres[b])<=4*e or
               dist(view["points_px"][a],view["points_px"][b])<=4*err
               for a,b in combinations(landmarks,2)):
            raise ValueError("Use distinct held-out locations on both faces")
        if any(dist(view["points_px"][a],view["points_px"][b])<=4*err
               for a in landmarks for b in view["pitch_points"]):
            raise ValueError("Keep the reference row out of the joint check")
    if len({(x>w/2,y>h/2) for x,y in centres.values()})!=4 or any(
            max(p[i] for p in centres.values())-min(p[i] for p in centres.values())<d/2
            for i,d in enumerate((w,h))):
        raise ValueError("Spread the shared bores over the four corners")
    corners = fit["corners_px"]
    project = plane_projector(dict(px=corners,mm=[[0,0],[w,0],[w,h],[0,h]]))
    jitter = max(dist(project((x,y)),project((x+i,y+j))) for x,y in
                 [*corners,*view["points_px"].values()] for i in (-err,err) for j in (-err,err))
    def orient(p):
        x,y = project(p)
        return (w-x,y) if fit["reflect"]=="x" else (x,h-y)
    pts = {key:orient(p) for key,p in view["points_px"].items()}
    # Apply the existing regularity and scale checks in the rectified pixel frame.
    flat = provisional_view(dict(face="front",axis=view["axis"],straight_on=True,
        bounds_px=[0,0,w,h],error_px=jitter,points_px=pts,pitch_points=view["pitch_points"]),
        reference,count)
    size,coords,reading,cal = straight(flat,jitter)
    factor = cal["mm_per_px"]
    errors = {key:dist(pts[key],p)*factor for key,p in centres.items()}
    residual = max(errors.values())
    if residual>min(positive(fit["max_error_mm"]),2*(jitter+e)*factor):
        raise ValueError(f"Independent landmark correspondence failed by {residual:.3f} mm")
    cal.update(aspect_image=front["image"],reflect=fit["reflect"],held_out_errors_mm=errors,
               rectified_error_px=jitter,inner_spans_mm={k:[(r-l)*factor,(b-t)*factor]
                   for k,(l,t,r,b) in bores.items()})
    return size,coords,[v+2*e*factor+residual for v in reading],cal


def ring_aspect(view, reference, count):
    """Recover rectangular aspect from a round rim, reserving a second rim for checks."""
    import numpy as np

    fit = view["ring_aspect"]
    keys = [fit["fit"], fit["check"]]
    points, rims = view["points_px"], fit["rims_px"]
    landmarks = keys+[fit["via"]]
    if (set(view)-{"image","source","option","face","error_px","axis","rows",
                   "pitch_points","points_px","edge_samples_px","ring_aspect"}
            or "cross_check" in reference or view["axis"]!="x"
            or len(set(landmarks))!=3 or set(rims)!=set(keys)
            or not set(landmarks)<=points.keys()
            or set(landmarks).intersection(view["pitch_points"])):
        raise ValueError("Use a horizontal pitch row, two distinct rims and a separate via")
    error = positive(view["error_px"])
    plane = dict(mm=[[0,0],[1,0],[1,1],[0,1]],edge_samples_px=view["edge_samples_px"])
    corners = edge_frame(plane,error)
    project = plane_projector(dict(px=corners,mm=plane["mm"]))
    centers = {k:np.array(project(p)) for k,p in points.items()}
    if any(not np.all((0<c)&(c<1)) for c in centers.values()):
        raise ValueError("Place observed centres inside the fitted face")

    # With width one, dx**2 + (height/width)**2 * dy**2 is constant.
    def offsets(key):
        samples = rims[key]
        if len(samples)<8 or any(dist(point(a),point(b))<=2*error for a,b in combinations(samples,2)):
            raise ValueError("Sample at least eight separated points around each rim")
        return np.array([project(p) for p in samples])-centers[key]

    x,y = offsets(keys[0]).T
    solution,_,rank,_ = np.linalg.lstsq(np.column_stack([y*y,np.ones_like(y)]),-x*x,rcond=None)
    if rank!=2 or solution[0]<=0 or not np.isfinite(solution[0]):
        raise ValueError("Cannot infer aspect from this rim")
    aspect = float(solution[0]**.5)

    def rectified(p):
        u,v = project(p)
        return u,v*aspect

    coords = {k:rectified(p) for k,p in points.items()}
    jitter = max(dist(rectified((u,v)),rectified((u+i,v+j))) for u,v in
                 [*corners,*points.values()] for i in (-error,error) for j in (-error,error))
    radii = {}
    for key in keys:
        dx,dy = (offsets(key)*[1,aspect]).T
        angles = np.sort(np.arctan2(dy,dx))
        lengths = np.hypot(dx,dy)
        r = float(np.mean(lengths))
        if (np.diff(np.r_[angles,angles[0]+2*np.pi]).max()>np.pi/2
                or r<5*jitter or max(abs(lengths-r))>min(2*jitter,.10*r)):
            raise ValueError("Unresolved, incomplete or noncircular rim after rectification")
        radii[key] = r
    via = coords[fit["via"]]
    if (dist(*(coords[k] for k in keys))<=sum(radii.values())+2*jitter
            or abs(via[0]-.5)<3*jitter
            or any(dist(via,coords[k])<=radii.get(k,0)+2*jitter
                   for k in keys+view["pitch_points"])
            or any(abs(coords[k][1]-coords[view["pitch_points"][0]][1])<aspect/3 for k in keys)):
        raise ValueError("Separate the rings, off-centre via and pitch controls")
    flat = provisional_view(dict(face=view["face"],axis="x",straight_on=True,
        bounds_px=[0,0,1,aspect],error_px=jitter,points_px=coords,pitch_points=view["pitch_points"]),
        reference,count)
    size,locations,reading,cal = straight(flat,jitter)
    # Additional height allowance for reading both orthogonal projected diameters.
    reading[1] += size[1]*2*jitter/(radii[keys[0]]-jitter)
    factor = cal.pop("mm_per_px")
    cal.update(aspect=aspect,virtual_corners_px=corners,rectified_error_mm=jitter*factor,
               rim_radii_mm={k:v*factor for k,v in radii.items()},via=fit["via"])
    return size,locations,reading,cal


def check_ring_pair(reports):
    if (len(reports)!=2 or {r["face"] for r in reports}!={"front","rear"}
            or any(r["method"]!="ring_aspect" for r in reports)):
        raise ValueError("Ring aspect requires two independently observed opposite faces")
    a,b = reports
    one,two = (r["calibration"] for r in reports)
    limit = min(.5,2*(one["rectified_error_mm"]+two["rectified_error_mm"]))
    shared = [one["via"],*one["rim_radii_mm"],*one["pitch_points"]]
    if (one["via"]!=two["via"] or one["pitch_points"]!=two["pitch_points"]
            or one["rim_radii_mm"].keys()!=two["rim_radii_mm"].keys()
            or one["virtual_corners_px"]==two["virtual_corners_px"]
            or dist(a["size_mm"],b["size_mm"])>limit
            or any(dist(a["points_mm"][k],b["points_mm"][k])>limit for k in shared)):
        raise ValueError("Ring estimates disagree across faces. Check via, edges and pin order")


def disk_view(view, reference, count):
    """Estimate a clipped disk from parallel equal rows and four surviving rim arcs."""
    import numpy as np
    disk = view["disk"]
    if (set(view) - {"disk", "face", "image", "source", "option", "error_px", "points_px"}
            or "cross_check" in reference):
        raise ValueError("Keep disk measurements separate from other scale methods")
    pts = view["points_px"]
    rows = disk["rows"]
    if (len(rows) != 2 or count < 3 or any(not isinstance(row,list) or len(row) != count for row in rows)
            or len(set(rows[0]+rows[1])) != 2*count):
        raise ValueError("Observe two complete, distinct equal-length rows on the disk")
    # Rows are named in the model frame. Restore photo order to solve the projection.
    top, bottom = rows
    if view["face"] == "rear":
        if disk["reflect"] == "y":
            top, bottom = bottom, top
        elif disk["reflect"] == "x":
            top, bottom = top[::-1], bottom[::-1]
        else:
            raise ValueError("Reflect one axis on the rear")
    elif "reflect" in disk:
        raise ValueError("Never mirror the front")
    pitch = reference["pitch_mm"]
    span = (count-1)*pitch
    error = positive(view["error_px"])
    project = plane_projector(dict(px=[pts[k] for k in (top[0],top[-1],bottom[-1],bottom[0])],
                                   mm=[[0,0],[span,0],[span,1],[0,1]]))
    # Row separation is unknown. For a round rim x² + h²y² + ax + by + c = 0.
    rim = [point(p) for p in disk["rim_px"]]
    if len(set(rim)) < 12:
        raise ValueError("Sample at least twelve distinct points across the four arcs")
    x,y = np.array([project(p) for p in rim]).T
    matrix = np.stack([y*y,x,y,np.ones_like(x)],axis=1)
    if np.linalg.cond(matrix) > 1e5:
        raise ValueError("Insufficient rim coverage")
    k,a,b,c = map(float,np.linalg.lstsq(matrix,-x*x,rcond=None)[0])
    h = positive(k)**.5
    cx,cy = -a/2,-b/(2*h)
    radius = positive(cx*cx+cy*cy-c)**.5
    residual = float(max(abs(np.hypot(x-cx,y*h-cy)-radius)))
    for sx,sy in ((1,1),(1,-1),(-1,-1),(-1,1)):
        arc = (x-cx)[(sx*(x-cx)>0) & (sy*(y*h-cy)>0)]
        if len(arc)<3 or np.ptp(arc)<.25*radius:
            raise ValueError("Spread rim samples across all four quadrants")

    def metric(p):
        u,v = project(p)
        return u-cx, v*h-cy

    jitter = max(dist(metric((u+du,v+dv)),metric((u,v)))
                 for u,v in rim+list(pts.values())
                 for du,dv in ((error,0),(-error,0),(0,error),(0,-error)))
    if jitter*4 >= min(pitch,h) or residual > min(2*jitter,.03*radius):
        raise ValueError("Disk rim or contact spacing unresolved")
    held = max(dist(metric(pts[key]), (i*pitch-cx, j*h-cy))
               for j,row in enumerate((top,bottom)) for i,key in enumerate(row[1:-1],1))
    if held > min(2*jitter,.15*pitch):
        raise ValueError("Interior contacts contradict the disk projection")
    # Flat sides and notch lips define actual extents, not the parent circle.
    edges = [metric(pts[key])[i%2] for i,key in enumerate(disk["extrema"])]
    left,up,right,down = edges
    if any(d < .88*radius or d > radius+2*jitter for d in (-left,-up,right,down)):
        raise ValueError("Check disk extrema in raw left, top, right, bottom order")
    w,height = right-left, down-up
    coords = []
    for p in pts.values():
        u,v = metric(p)
        if (hypot(u,v)>radius+2*jitter or not left-2*jitter <= u <= right+2*jitter
                or not up-2*jitter <= v <= down+2*jitter):
            raise ValueError("Observation outside disk extents")
        coords.append([right-u if disk.get("reflect")=="x" else u-left,
                       down-v if disk.get("reflect")=="y" else v-up])
    size = [w,height]
    reading = [2*jitter*(1+d/min(span,h))+residual for d in size]
    return size,coords,reading,dict(radius_mm=radius, row_span_mm=h, rim_residual_mm=residual,
                                   interior_error_mm=held, pitch_points=rows[0]+rows[1])


def corroborate(reports, checks):
    """Compare additional same-revision evidence without fitting the estimate to it."""
    if not isinstance(checks, list):
        raise ValueError("Supply a list of corroborating dimensions")
    for check in checks:
        if (not isinstance(check, dict) or check.get("option") != reports[0]["option"]
                or not isinstance(check.get("source"), str) or not check["source"].strip()
                or not isinstance(check.get("independent"), bool)):
            raise ValueError("Check corroboration source, option and independence")
        span = check["span"]
        stated = positive(check["mm"])
        uncertainty = positive(check["error_mm"])
        compared = False
        for report in reports:
            if span in ("width", "height"):
                axis = int(span == "height")
                value = report["size_mm"][axis]
                error = report["reading_error_mm"][axis]
            elif isinstance(span, list) and len(span) == 2 and span[0] != span[1]:
                positions = report["points_mm"]
                if not set(span) <= positions.keys():
                    continue
                value = dist(*(positions[k] for k in span))
                error = hypot(*report["reading_error_mm"])
            else:
                raise ValueError("Compare width, height or two distinct named points")
            compared = True
            if abs(value-stated) > uncertainty + error:
                raise ValueError(f"Conflicting corroboration for {span} from {check['source']} "
                                 f"against {report['image']} ({value:.3f} vs {stated:g} mm)")
            report.setdefault("corroboration", []).append(
                dict(source=check["source"], independent=check["independent"],
                     span=span, observed_mm=value, stated_mm=stated, difference_mm=value-stated))
        if not compared:
            raise ValueError(f"Missing observed endpoints for corroboration of {span}")


def daughterboard(view, error, parent):
    """Translate a dimensioned rear adapter onto its parent via a shared row."""
    if (parent["face"] != "front" or view["face"] != "rear" or
            parent["method"] == "daughterboard" or view.get("straight_on") is not True):
        raise ValueError("Use a front parent and an aligned, dimensioned rear adapter")
    size, local, uncertainty, calibration = dimensioned(view, error)
    points = dict(zip(view["points_px"], local))
    ref = view["daughterboard"]["shared_row"]
    if ref not in parent["rows"] or ref not in view.get("rows", {}):
        raise ValueError("Supply the shared row in both views")
    names = parent["rows"][ref]["points"]
    if (len(names) < 4 or len(set(names)) != len(names) or
            view["rows"][ref]["points"] != names or not set(names) <= points.keys()):
        raise ValueError("Identify the same complete row of at least four joints")
    # Use just the inner pair for translation. Both ends remain independent.
    i = len(names)//2
    anchors = names[i-1:i+1]
    if view["rows"][ref]["axis"] not in ("x","y"):
        raise ValueError("Identify shared row direction")
    shifts = [[parent["points_mm"][n][j]-points[n][j] for j in (0,1)] for n in names]
    dx,dy = [sum(x)/2 for x in zip(*shifts[i-1:i+1])]
    worst = max(dist((dx,dy), delta) for delta in shifts)
    limit = positive(view["daughterboard"]["max_error_mm"])
    if worst > limit or 2*limit >= min(parent["rows"][ref]["gaps_mm"]):
        raise ValueError("Adapter joints disagree or tolerance cannot distinguish adjacent pins")
    coords = [[x+dx,y+dy] for x,y in local]
    for x,y in coords:
        if not (0 <= x <= parent["size_mm"][0] and 0 <= y <= parent["size_mm"][1]):
            raise ValueError("Projected contact outside parent")
    calibration.update(adapter_size_mm=size, translation_mm=[dx,dy], anchors=anchors,
                       worst_joint_error_mm=worst)
    return parent["size_mm"], coords, [a+b+worst for a,b in zip(
            parent["reading_error_mm"], uncertainty)], calibration


def measure(data):
    reports = []
    previous = None
    if "provisional" in data:
        ref = data["provisional"]
        if not isinstance(ref, dict) or not all(isinstance(ref.get(k),str) and ref[k].strip()
                                                for k in ("basis","limits")):
            raise ValueError("Record the visual basis and limits of the provisional connector choice")
        if "dip4_span_mm" in ref:
            dip4_footprint(ref)
        else:
            count = candidate_pitch(ref)
        if "cross_check" in ref:
            check = ref["cross_check"]
            pair = check["points"]
            if (candidate_pitch(check) != 2 or not isinstance(pair, list)
                    or len(pair) != 2 or len(set(pair)) != 2):
                raise ValueError("Use a separate two-pole footprint and both corresponding centres")
    for view in observed_views(data):
        if not all(isinstance(view.get(k),str) and view[k].strip() for k in ("image","option","source")):
            raise ValueError("Record image, selected option and independent source for the reference")
        if view["face"] not in ("front","rear") or not isinstance(view["points_px"],dict):
            raise ValueError("Use a front or rear view with named point observations")
        if reports and reports[0]["option"] != view["option"]:
            raise ValueError("Cannot reconcile different options")
        if any(report["image"]==view["image"] for report in reports):
            raise ValueError("Independent views require different image identifiers")
        for p in view["points_px"].values():
            point(p)
        if "provisional" in data and "dip4_span_mm" in ref:
            if "dip4_groups" not in view:
                raise ValueError("Supply all repeated DIP-4 lands in each view")
        elif "dip4_groups" in view:
            raise ValueError("DIP-4 landmarks require provisional package evidence")
        elif "ring_aspect" in view:
            if "provisional" not in data:
                raise ValueError("Ring aspect needs a provisional pitch")
        elif "paired_bounds" in view:
            if "provisional" not in data or "cross_check" in ref:
                raise ValueError("Paired bounds require a single provisional reference")
        elif "aspect_pair" in view:
            if "provisional" not in data:
                raise ValueError("A paired aspect estimate needs a provisional connector")
        elif "disk" in view:
            if "provisional" not in data:
                raise ValueError("Disk projections need an explicit provisional scale")
        elif "provisional" in data:
            view = provisional_view(view, ref, count)
        elif "pitch_points" in view:
            raise ValueError("Named pitch points require an explicit provisional scale")
        elif ("corners_px" in view or "rotate_cw" in view) and "size_mm" not in view:
            raise ValueError("Rotated rectangles need both stated dimensions")
        method = perspective if "plane" in view else straight
        if "size_mm" in view:
            method = dimensioned
        if "dip4_groups" in view:
            method = dip4_view
            size,coords,uncertainty,calibration = method(view,ref,positive(view["error_px"]))
        elif "daughterboard" in view:
            if (not reports or "provisional" in data or "size_mm" not in view or
                    {"plane","ring_aspect","disk","registration","aspect_pair","paired_bounds",
                     "affine_front","affine_rear"}.intersection(view)):
                raise ValueError("Supply a measured parent first and a dimensioned adapter")
            method = daughterboard
            size,coords,uncertainty,calibration = method(view,positive(view["error_px"]),reports[-1])
        elif "ring_aspect" in view:
            method = ring_aspect
            size,coords,uncertainty,calibration = method(view,ref,count)
        elif "paired_bounds" in view:
            method = paired_bounds
            size,coords,uncertainty,calibration = method(view,previous,reports)
        elif "aspect_pair" in view:
            method = aspect_pair
            size,coords,uncertainty,calibration = method(view,ref,count)
        elif "disk" in view:
            method = disk_view
            size,coords,uncertainty,calibration = method(view,ref,count)
        elif "registration" in view and not {"affine_rear","affine_front"}.intersection(view):
            method = registered_face
            size,coords,uncertainty,calibration = method(view,positive(view["error_px"]),reports,previous)
        else:
            if "affine_rear" in view:
                method = affine_rear
            elif "affine_front" in view:
                method = affine_front
            size, coords, uncertainty, calibration = method(view, positive(view["error_px"]))
        if "provisional" in data:
            calibration.update(provisional=True, assumed_pitch_mm=ref["pitch_mm"],
                               candidate=ref["oomp"])
            if "pitch_points" in view:
                calibration["pitch_points"] = view["pitch_points"]
        if any(d <= u for d,u in zip(size,uncertainty)):
            raise ValueError("Image uncertainty exceeds board size")
        positions = dict(zip(view["points_px"],coords))
        if "provisional" in data and "cross_check" in ref:
            if not set(pair).isdisjoint(view["pitch_points"]) or not set(pair) <= positions.keys():
                raise ValueError("Observe two separate check points outside the scale row")
            span = dist(*(positions[k] for k in pair))
            delta = abs(span-check["pitch_mm"])
            factor = calibration["mm_per_px"]
            jitter = 2*view["error_px"]*factor
            expected_error = jitter*(2**.5 + span/calibration["reference_span_mm"])
            if delta > expected_error or delta > .1*check["pitch_mm"]:
                raise ValueError("Secondary connector spacing contradicts the assumed scale")
            calibration.update(check_span_mm=span, check_residual_mm=delta)
        rows = {}
        if not isinstance(view.get("rows", {}), dict):
            raise ValueError("Rows must be keyed by connector reference")
        for row_id, row in view.get("rows", {}).items():
            if row["axis"] not in ("x", "y"):
                raise ValueError("Specify row axis x or y")
            points = [positions[key] for key in row["points"]]
            gaps, drift = row_check(points, row["axis"])
            rows[row_id] = dict(points=row["points"], gaps_mm=gaps, cross_axis_spread_mm=drift,
                             mean_interval_mm=sum(gaps)/len(gaps))
        reports.append(dict(image=view["image"],option=view["option"],face=view["face"],method=method.__name__,
                            size_mm=size, reading_error_mm=uncertainty, calibration=calibration,
                            points_mm=positions, rows=rows,
                            mounting_offsets_mm={key:[x-size[0]/2,size[1]/2-y]
                                                 for key,(x,y) in zip(view["points_px"],coords)}))
        previous = view
    if not reports:
        raise ValueError("No views supplied")
    if any(r["method"]=="ring_aspect" for r in reports):
        check_ring_pair(reports)
    for a,b in combinations(reports,2):
        limits = [x+y for x,y in zip(a["reading_error_mm"],b["reading_error_mm"])]
        if any(abs(x-y)>e for x,y,e in zip(a["size_mm"],b["size_mm"],limits)):
            raise ValueError(f"Conflicting PCB sizes in {a['image']} and {b['image']}")
        for name in a["points_mm"].keys() & b["points_mm"].keys():
            if dist(a["points_mm"][name],b["points_mm"][name]) > hypot(*limits):
                raise ValueError(f"Conflicting position for {name}. Check face, top edge and scale")
    corroborate(reports, data.get("corroboration", []))
    return reports


def circular_cutout_centres(board):
    """C indices follow the full cutout list, including intervening slots."""
    return {f"C{i}": cut["center"]
            for i, cut in enumerate((board.get("breakout_outline") or {}).get("cutouts", []), 1)
            if isinstance(cut, dict) and set(cut) == {"center", "diameter"}}


def view_coverage(board, reports):
    """Explain which observed points the mixed study comparison could actually check."""
    observed = set().union(*(r["points_mm"] for r in reports))
    for a, b in combinations(reports, 2):
        shared = sorted(a["points_mm"].keys() & b["points_mm"].keys())
        pair = f"{a['image']} / {b['image']}"
        if not shared:
            yield f"{pair}: no shared names. Only the outline size was compared."
        else:
            differences = {name: dist(a["points_mm"][name], b["points_mm"][name]) for name in shared}
            worst = max(shared, key=differences.get)
            yield (f"{pair}: {len(shared)} shared point(s) after orientation: {', '.join(shared)}. "
                   f"Largest separation {differences[worst]:.3f} mm at {worst}.")
    spec = board.get("interface") or {}
    if spec.get("kind") != "mixed":
        return
    from breakout_mixed import connector_groups
    expected = {f"{g['ref']}.{pad}" for g in connector_groups(spec) for pad in g["pads"]}
    expected.update(f"H{i}" for i, _ in enumerate(board.get("mounting_holes", []), 1))
    expected.update(circular_cutout_centres(board))
    yield f"{len(observed & expected)}/{len(expected)} modelled centres compared with image points."
    if expected - observed:
        yield "Modelled without same-name image points: " + ", ".join(sorted(expected - observed))
    if observed - expected:
        yield "Image points outside the model comparison: " + ", ".join(sorted(observed - expected))


def check_board(board):
    """Where calibrated evidence is supplied, compare the actual study with every view."""
    if "photo_metrology" not in board:
        return []
    reports = measure(board["photo_metrology"])
    provisional = "provisional" in board["photo_metrology"]
    if provisional and board["interface"].get("kind") != "mixed":
        raise ValueError("Use explicit mixed contact locations for an inferred scale")
    for view in reports:
        if view["option"] != board.get("study_review",{}).get("option"):
            raise ValueError("Calibration option differs from study_review.option")
        for i, field in enumerate(("breakout_pcb_width","breakout_pcb_height")):
            tolerance = 0 if view["method"] == "dimensioned" else view["reading_error_mm"][i]
            if abs(board[field]-view["size_mm"][i]) > tolerance+.0005:
                raise ValueError(f"Check {field} against {view['image']}")
        if board["interface"].get("kind") == "mixed":
            from breakout_mixed import connector_groups, pad_positions
            groups = connector_groups(board["interface"])
            ordered = {g["ref"]: [f"{g['ref']}.{pad}" for pad in g["pads"]] for g in groups}
            for ref, row in view["rows"].items():
                if row["points"] != ordered.get(ref):
                    raise ValueError(f"Check observed row {ref} against physical pad order")
            known = {f"{g['ref']}.{pad}":pos for g in groups
                     for pad,pos in zip(g["pads"],pad_positions(g))}
            for i, (x,y) in enumerate(board.get("mounting_holes",[]),1):
                known[f"H{i}"] = [board["breakout_pcb_width"]/2+x,board["breakout_pcb_height"]/2-y]
            # Preserve older calibrations that use named edge points instead.
            cuts = circular_cutout_centres(board)
            if any(cuts.keys() & report["points_mm"].keys() for report in reports):
                known.update(cuts)
            if provisional:
                if not all(g.get("location_only") for g in groups):
                    raise ValueError("Inferred geometry supports drawing-only connector locations")
                if view["method"]=="dip4_view":
                    lands = set(view["calibration"]["dip4_errors_mm"])
                    if (known.keys() & lands or not known.keys() <= view["points_mm"].keys()
                            or not any(k.startswith("J") for k in known)
                            or any(dist(view["points_mm"][k],view["points_mm"][u])<.5
                                   for k in known for u in lands)):
                        raise ValueError("Keep the package check separate and observe every modelled centre")
                elif not set(view["calibration"]["pitch_points"]) <= {
                        key for key in known if key.startswith("J")}:
                    raise ValueError("Match the candidate row to modelled contact names")
            for name,p in view["points_mm"].items():
                if name in known and dist(known[name],p)>hypot(*view["reading_error_mm"])+.001:
                    raise ValueError(f"Check {name} against {view['image']}")
                if (provisional or view["method"] == "daughterboard") and name in known:
                    # A short pitch span can make the overall size uncertainty
                    # larger than a pitch. Check the assignment independently
                    # in the common frame so a shifted row cannot pass on scale alone.
                    xy = [p[i]*board[field]/view["size_mm"][i] for i,field in
                          enumerate(("breakout_pcb_width","breakout_pcb_height"))]
                    for other,q in known.items():
                        if other != name and dist(xy,q) <= dist(xy,known[name]):
                            raise ValueError(f"Ambiguous position {name} near {other} in {view['image']}")
    if provisional:
        missing = known.keys() - set().union(*(r["points_mm"] for r in reports))
        if missing:
            raise ValueError("Missing photo observations for " + ", ".join(sorted(missing)))
    return reports


def contact_warnings(board, reports):
    """Flag surveyed centres that may lie past an edge within reading error."""
    spec = board.get("interface") or {}
    if spec.get("kind") != "mixed":
        return
    from breakout_mixed import connector_groups, pad_positions
    for group in connector_groups(spec):
        if not group.get("location_only"):
            continue
        for pad, (x, y) in zip(group["pads"], pad_positions(group)):
            name = f"{group['ref']}.{pad}"
            for report in reports:
                if name not in report["points_mm"]:
                    continue
                u, v = report["points_mm"][name]
                w, h = board["breakout_pcb_width"], board["breakout_pcb_height"]
                margins = [min(x, w-x, u, w-u), min(y, h-y, v, h-v)]
                for axis, margin, error in zip("XY", margins, report["reading_error_mm"]):
                    if margin <= error:
                        yield (f"{name} {axis} centre to bounding edge {margin:.2f} mm "
                               f"within {error:.2f} mm reading error for {report['image']}. "
                               "Verify position on a sample. Copper and drill clearance unknown.")


def mounting_warnings(board, reports):
    """Flag cases where photo readings cannot establish a positive edge web."""
    if not board.get("mounting_holes") or not board.get("hole_diameter_mm"):
        return
    w, h = board["breakout_pcb_width"], board["breakout_pcb_height"]
    radius = board["hole_diameter_mm"]/2
    if board.get("breakout_outline") or board.get("corner_radius_mm"):
        from breakout_outline import Outline, rounded_rectangle
        spec = board.get("breakout_outline") or rounded_rectangle(w,h,board["corner_radius_mm"])
        profile = Outline(spec,w,h)
        for i, (x, y) in enumerate(board["mounting_holes"], 1):
            web = profile.edge_web((w/2+x,h/2-y),radius)
            yield (f"H{i} nominal profile web {web:.2f} mm. Check bore webs against the actual profile. "
                   "Bounding edges alone cannot prove fit.")
            for report in reports:
                if f"H{i}" in report["points_mm"]:
                    # Orientation of the closest edge is arbitrary. Use both
                    # error axes and allow for sampling of the curved profile.
                    error = hypot(*report["reading_error_mm"])
                    if web <= error + .001:
                        yield (f"H{i} profile web {web:.2f} mm within {error:.2f} mm reading error "
                               f"for {report['image']}. Verify before drilling.")
        return
    for i, (x, y) in enumerate(board["mounting_holes"], 1):
        name = f"H{i}"
        margins = [w/2-abs(x)-radius, h/2-abs(y)-radius]
        for report in reports:
            if name not in report["points_mm"]:
                continue
            for axis, web, error in zip("XY", margins, report["reading_error_mm"]):
                if web <= error:
                    yield (f"{name} {axis} web {web:.2f} mm within {error:.2f} mm reading error "
                           f"for {report['image']}. Verify before drilling.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file",type=Path,help="Source working.yaml or one local calibration worksheet")
    parser.add_argument("--via-reflection", choices=("x","y"),
                        help="Reproject a front_reference via into a single rear view, reflecting X or Y")
    args = parser.parse_args()
    try:
        board = yaml.load(args.file.read_bytes(),Loader=EvidenceLoader)
        evidence = board["photo_metrology"]
        reports = check_board(board) if "interface" in board else measure(evidence)
        if args.via_reflection:
            residual = check_shared_via(board, args.via_reflection)
            print(f"Shared via residual {residual:.3f} mm. Registration only. Absolute scale unverified.")
        if "provisional" in evidence:
            print("PROVISIONAL. All lengths depend on an assumed pitch. Absolute scale unknown.")
        print("PHOTO ESTIMATES ONLY. Reading errors exclude reference tolerances and lens distortion.")
        for row in reports:
            print(yaml.safe_dump(row,sort_keys=False,allow_unicode=True))
        for line in view_coverage(board, reports):
            print("COVERAGE:", line)
        for warning in contact_warnings(board, reports):
            print("CAUTION:", warning)
        for warning in mounting_warnings(board, reports):
            print("CAUTION:", warning)
    except (TypeError,ValueError,KeyError,OSError,yaml.YAMLError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
