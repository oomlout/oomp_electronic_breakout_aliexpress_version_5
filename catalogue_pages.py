"""Project pages for human readers and automated consumers."""
from collections import Counter
from action_generate_navigation import PRES, relative
from breakout_checks import provisional_label
from tools.catalogue_layout import LAYOUT

NOTICE = "AI-generated CAD images and instructions. Errors possible."
ORIGIN = ("This is an entirely AI-generated coding project. The source code is largely unreadable by humans, "
          "but usable generated files are included. It is published so others can use their own AI tools "
          "to understand, modify and regenerate the design.")


def landing(root, boards):
    status=Counter(row.status for row in boards)
    complete=status["Interface study"]
    provisional = sum(r.status == "Interface study" and bool(provisional_label(r.data)) for r in boards)
    drawings=sum("Dimensions" in r.files and r.status!="Rebuild needed" for r in boards)
    text=["# AliExpress breakout boards",NOTICE,"## Summary",
          "Compare PCB outlines, find a connector pin and check whether a board will fit an enclosure. "
          "Each study pairs printable drawings with a KiCad interface model and STEP geometry.",
          "Based on the AliExpress listings linked from each board, with connector models from "
          "[OOMP Electronics](https://github.com/oomlout/oomp_electronic_version_5) and the "
          "[KiCad libraries](https://www.kicad.org/libraries/).",
          "**[Browse all boards](navigation/)** · [Drawing gallery](presentation/) · [AI guide](README_AI.md)"]
    if (root/"presentation/catalogue.png").is_file():
        text.append("[![Four board models on their dimension drawings](presentation/catalogue.png)](presentation/catalogue.png)")
        labels=[]
        for pattern,*_,title in LAYOUT:
            for r in boards:
                if r.folder.match(pattern):
                    labels.append(f"[{title}]({r.link(root)})")
        if labels:
            text.append("*Clockwise from top left in the Blender scene* — "+", ".join([labels[i] for i in (0,1,3,2) if i<len(labels)])+".")
    text.extend([ORIGIN,"## Details",
        f"**{len(boards)} records** · {complete} interface studies · {status['Listing only']} listings awaiting study"
        + (f" · {status['Rebuild needed']} awaiting rebuild" if status["Rebuild needed"] else "")
        + (f" · {status['Partial study']} partial studies" if status["Partial study"] else ""),
        "Dimensions are in millimetres. The outlines show the PCB. Knobs, terminals and other parts can extend beyond its edges. "
        "Check the actual board revision, mounting holes and terminal order before making a holder.",
        "## Parts",
        "Open a board folder for its pin guide, bill of materials and editable files. The inventory distinguishes confirmed catalogue matches from candidates and unidentified parts.",
        "## Assembly",
        "The models show connector placement and estimated component clearances. Internal circuits and assembly procedures are outside the scope of these studies. "
        "See the [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5) for mounting options."])
    if provisional:
        text.insert(text.index("## Parts"),
                    f"**Assumed connector pitch in {provisional} of {complete} studies.** "
                    "Look for “Provisional scale” on their drawings. Measure the actual board before cutting or drilling.")
    if drawings and (root/"presentation/dimensions.pdf").is_file():
        text.insert(text.index("## Parts"),"[Print the A4 dimension book](presentation/dimensions.pdf) · [Regenerate the catalogue](README_AI.md#catalogue-maintenance)")
    return "\n\n".join(text)


def gallery_page(root,boards):
    base=root/"presentation"
    lines=["# Board drawings",NOTICE,
           "[Catalogue](../navigation/) · [Project overview](../) · [Generation instructions](../README_AI.md#catalogue-maintenance)"]
    resources=[f"[{name}]({file})" for name,file in (("Print all dimensions","dimensions.pdf"),
               ("Blender scene","catalogue.blend"),("Full render","catalogue.png")) if (base/file).is_file()]
    if resources:
        lines.append(" · ".join(resources))
    lines.append("Select a model to open its board folder. Select the full drawing below it for the A4 PDF. "
                 "Each sheet has its own scale. Hole locations are omitted where they lack supporting evidence.")
    rows=[r for r in boards if "Dimensions" in r.files and r.status!="Rebuild needed"]
    for i in range(0,len(rows),2):
        pair=rows[i:i+2]
        def line(cells):
            return "| "+" | ".join(cells)+" |"
        lines.append("\n".join([
            line(f"[{r.title}]({r.link(base)})" for r in pair),
            line([":---:"]*len(pair)),
            line(r.thumbnail(base,width=405) for r in pair),
            line(r.size+" · "+ " · ".join(f"[{k}]({relative(base,r.folder/v)})" for k,v in r.files.items()
                                         if k in ("Dimensions","Pinout","STEP")) for r in pair)]))
    return "\n\n".join(lines)


def maintenance(boards):
    lines=["## Catalogue maintenance",
        "Edit a board in `config/part_details/<id>/working.yaml`. Run `.\\make <id> --check` to verify the two populated records, generated files and checks. "
        "A current source hash alone does not verify the CAD or physical part.",
        "| Command from the checkout | Result |\n| --- | --- |\n"
        "| `action_generate_navigation.bat` | Rebuild the taxonomy tree, leaf IDs and [machine index](navigation/catalogue.json). |\n"
        "| `action_documentation_regenerate.bat` | Refresh the bookmarked dimension book, navigation, drawing gallery and paired READMEs. |\n"
        "| `action_documentation_regenerate_all.bat` | Also export the example KiCad boards and render the packed Blender scene. |\n"
        "| `py -3.12 action_documentation.py --preview` | Render a draft in `build/gallery/` without replacing published graphics. |",
        "The [scene layout](tools/catalogue_layout.py) selects four folders. The [Blender script](tools/render_catalogue.py) places true-scale KiCad meshes on reduced images of their complete A4 drawings. "
        "The printed scale applies to the PDF at 100%, never the scene. Set `BLENDER_EXE` for a different Blender 5 executable and `KICAD_ROOT` for the KiCad installation. "
        "Only the full command updates the scene. Refresh the book after changes to drawings.",
        "The human and AI pages use generated markers. Keep manual notes outside them. The navigation tree belongs to the generator. "
        "The [OOBB README guidelines](https://github.com/oomlout/oomlout_oobb_version_5/blob/main/README_GUIDELINES.md) govern the public pages.",
        "For unresolved studies see the [queue report](report/terra_studies.md) and "
        "[recovery procedure](kicad_agents/RECOVERY.md). Use the measurement form in the relevant row "
        "when a photograph cannot establish the bare board geometry.",
        "### Board records",
        "A study passes file and layout checks independently of physical measurement. "
        "The [provisional scale procedure](kicad_agents/GEOMETRY.md#provisional-connector-scale) "
        "records an assumed pitch in `photo_metrology.provisional`. The machine index marks these records "
        "with `geometry_status` set to `provisional`. Other studies can also contain photo estimates.",
        "| Source | Status | Technical notes |\n| --- | --- | --- |"]
    for r in boards:
        notes=f"[AI notes](parts/{r.folder.name}/README_AI.md)" if (r.folder/"README_AI.md").is_file() else "Pending"
        form = r.data.get("specimen_requirements", {}).get("form")
        if form and (r.folder.parents[1]/form).is_file():
            link = f"[Measurement form]({form})"
            notes = link if notes == "Pending" else notes + " / " + link
        status = r.status + (" · " + provisional_label(r.data) if provisional_label(r.data) else "")
        lines[-1]+=f"\n| [{r.title}](config/part_details/{r.folder.name}/working.yaml) | {status} | {notes} |"
    return "\n\n".join(lines)
