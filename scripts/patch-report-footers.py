#!/usr/bin/env python3
"""Post-process the Harch delivery report DOCX:
1. Map each section's footerReference to its footer part via document.xml.rels.
2. Patch the PAGE field instrText: upperRoman sections -> \\* ROMAN,
   decimal sections -> \\* arabic (WPS compatibility).
3. Strip empty <w:pgNumType/> elements.
"""
import re
import shutil
import sys
import zipfile
from pathlib import Path

path = Path(sys.argv[1])
tmp = path.with_suffix(".tmp.docx")

with zipfile.ZipFile(path, "r") as zin:
    names = zin.namelist()
    contents = {n: zin.read(n) for n in names}

doc_xml = contents["word/document.xml"].decode("utf-8")
rels_xml = contents["word/_rels/document.xml.rels"].decode("utf-8")

# rId -> footer target
rid_to_target = dict(re.findall(r'<Relationship Id="([^"]+)"[^>]*Target="([^"]+)"', rels_xml))

# sectPr blocks in order
sect_blocks = re.findall(r"<w:sectPr[^>]*>.*?</w:sectPr>", doc_xml, flags=re.S)
footer_fmt = {}  # footer part name -> 'roman' | 'arabic'
for block in sect_blocks:
    fmt_m = re.search(r'<w:pgNumType[^>]*w:fmt="([^"]+)"', block)
    ref_m = re.search(r'<w:footerReference[^>]*r:id="([^"]+)"', block)
    if not ref_m:
        continue
    target = rid_to_target.get(ref_m.group(1))
    if not target:
        continue
    part = "word/" + target.lstrip("/")
    fmt = fmt_m.group(1) if fmt_m else "decimal"
    footer_fmt[part] = "roman" if "oman" in fmt else "arabic"

print("footer mapping:", footer_fmt)

for part, kind in footer_fmt.items():
    if part not in contents:
        continue
    xml = contents[part].decode("utf-8")
    switch = "ROMAN" if kind == "roman" else "arabic"
    xml = re.sub(
        r"(<w:instrText[^>]*>)\s*PAGE\s*(</w:instrText>)",
        r"\1 PAGE \\* " + switch + r" \\* MERGEFORMAT \2",
        xml,
    )
    contents[part] = xml.encode("utf-8")
    print(f"patched {part} -> {switch}")

# Strip empty pgNumType (cover section artifact)
doc_xml = doc_xml.replace("<w:pgNumType/>", "")
contents["word/document.xml"] = doc_xml.encode("utf-8")

with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for n in names:
        zout.writestr(n, contents[n])
shutil.move(str(tmp), str(path))
print("footer post-process complete")
