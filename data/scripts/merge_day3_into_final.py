#!/usr/bin/env python3
"""Replace the final deck's المخطط and التنفيذ pages with the Day-3 workshop versions.

Base = the founder's UPLOADED final deck (which carries an edit he made himself: a drawing on the
المخطط page), NOT the repo copy - his changes must survive. Day-3 is the workshops deck.

Which slides, and why exactly these two: the Day-3 deck is 11 slides; only TWO of them are the same
template pages as the final deck - "مخطط النموذج" (Day-3 index 5 -> final index 7) and "خطة التنفيذ
ومتطلبات الفريق" (Day-3 index 7 -> final index 8). Both Day-3 versions are more fully built than the
final's (899 vs 287 chars; 817 vs 570) and carry their own diagram, which is what "already filled"
refers to. The other Day-3 slides (opportunities, rapid-prototyping tools, prototype plan, the
participant card) have no counterpart page in the 5-axis final template.

Slides are swapped WHOLE (shapes, table, images, background), not merged field by field. Both decks
are 12192000x6858000 EMU, so shapes transfer at 1:1 with no scaling.

The original upload is left untouched; the merge is written to a new file.
"""
from __future__ import annotations

import copy
from pathlib import Path

from pptx import Presentation
from pptx.opc.packuri import PackURI
from pptx.oxml.ns import qn

FIN_UP = Path("/root/.hermes/cache/documents/doc_bf16e06f0ec1_BloomShield_Rabigh_Final_AR (3).pptx")
DAY3 = Path("/root/.hermes/cache/documents/doc_ec2b5c2ac938_BloomShield_Rabigh_Day3_workshops (2).pptx")
OUT = Path("/root/BloomShield_Rabigh_Final_MERGED.pptx")

R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
SKIP_RELTYPES = ("slideLayout", "notesSlide", "slideMaster", "theme")

dst = Presentation(str(FIN_UP))
src = Presentation(str(DAY3))
print(f"final: {len(dst.slides)} slides | day3: {len(src.slides)} slides")


def copy_slide(src_slide, dst_prs):
    """Append a copy of src_slide to dst_prs (shapes + table + images + background), return its index."""
    new = dst_prs.slides.add_slide(dst_prs.slide_layouts[0])
    for shp in list(new.shapes):                     # drop layout placeholders
        shp._element.getparent().remove(shp._element)

    # relate every non-layout/notes part the source slide uses, remapping rIds
    rid_map = {}
    for rid, rel in src_slide.part.rels.items():
        if any(k in rel.reltype for k in SKIP_RELTYPES):
            continue
        if rel.is_external:
            rid_map[rid] = new.part.rels.get_or_add_ext_rel(rel.reltype, rel.target_ref)
        else:
            rid_map[rid] = new.part.relate_to(rel.target_part, rel.reltype)

    def remap(el):
        for node in el.iter():
            for k, v in list(node.attrib.items()):
                if k.startswith(f"{{{R_NS}}}") and v in rid_map:
                    node.set(k, rid_map[v])

    # slide background, if the source defines one
    src_bg = src_slide._element.find(qn("p:bg"))
    if src_bg is not None:
        new._element.cSld.insert(0, copy.deepcopy(src_bg))
        remap(new._element.cSld[0])

    spTree = new.shapes._spTree
    for shp in src_slide.shapes:
        el = copy.deepcopy(shp._element)
        remap(el)
        spTree.append(el)
    return len(dst_prs.slides) - 1


# copy first (both land at the end), then rebuild the order
new_diagram = copy_slide(src.slides[5], dst)      # Day-3 مخطط النموذج
new_exec = copy_slide(src.slides[7], dst)         # Day-3 خطة التنفيذ
print(f"appended as indices {new_diagram} (diagram) and {new_exec} (execution)")

lst = dst.slides._sldIdLst
ids = list(lst)
order = [0, 1, 2, 3, 4, 5, 6, new_diagram, new_exec, 9, 10, 11]   # old 7 and 8 fall away
for el in ids:
    lst.remove(el)
for i in order:
    lst.append(ids[i])

print(f"result: {len(dst.slides)} slides")

# Parts copied from the other package keep their original partname, which can collide with a part
# already in this package (same "ppt/media/imageN.png") -> duplicate zip entries that PowerPoint can
# reject. Give any colliding part a fresh free name. Rels target parts by object, so renaming is safe.
seen = {}
renamed = 0
for part in list(dst.part.package.iter_parts()):
    name = str(part.partname)
    if name in seen and seen[name] is not part:
        part.partname = dst.part.package.next_partname(PackURI("/ppt/media/image%d.png"))
        name = str(part.partname)
        renamed += 1
    seen[name] = part
print(f"renamed {renamed} colliding part(s)")
OUT.parent.mkdir(parents=True, exist_ok=True)
dst.save(str(OUT))

chk = Presentation(str(OUT))
for i, s in enumerate(chk.slides):
    pics = sum(1 for sh in s.shapes if sh.shape_type == 13)
    tabs = [f"{len(sh.table.rows)}x{len(sh.table.columns)}" for sh in s.shapes if sh.has_table]
    first = ""
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip():
            first = sh.text_frame.text.strip().replace("\n", " ")[:44]
            break
    print(f"  [{i:2}] shapes={len(s.shapes):3} pics={pics} tables={tabs} | {first}")
print("wrote", OUT)
