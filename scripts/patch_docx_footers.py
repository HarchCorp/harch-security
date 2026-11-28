#!/usr/bin/env python3
"""patch_docx_footers.py — post-process docx for WPS compatibility.
1) Remove empty <w:pgNumType/> from document.xml (cover section).
2) Patch footer PAGE instrText with explicit format switches:
   first footerReference (front matter) -> PAGE \\* ROMAN \\* MERGEFORMAT
   second footerReference (body)        -> PAGE \\* arabic \\* MERGEFORMAT
Per docx skill references/toc.md and common-rules.md Rule 10.
"""
import sys, re, zipfile

def patch(path):
    zin = zipfile.ZipFile(path)
    items = {n: zin.read(n) for n in zin.namelist()}
    zin.close()
    docxml = items["word/document.xml"].decode("utf-8")
    rels = items["word/_rels/document.xml.rels"].decode("utf-8")

    # rId -> target map
    relmap = {}
    for m in re.finditer(r"<Relationship\b[^>]*/?>", rels):
        tag = m.group(0)
        rid = re.search(r'Id="([^"]+)"', tag)
        tgt = re.search(r'Target="([^"]+)"', tag)
        if rid and tgt:
            relmap[rid.group(1)] = tgt.group(1)

    # footerReference ids in document order (default type only)
    fr_ids = []
    for m in re.finditer(r"<w:footerReference\b[^>]*/>", docxml):
        tag = m.group(0)
        if 'w:type="default"' in tag:
            rid = re.search(r'r:id="([^"]+)"', tag)
            if rid:
                fr_ids.append(rid.group(1))

    fmt_for = {}
    if len(fr_ids) >= 1:
        fmt_for[fr_ids[0]] = "ROMAN"     # front matter section
    if len(fr_ids) >= 2:
        fmt_for[fr_ids[1]] = "arabic"     # body section

    patched = []
    for rid, fmt in fmt_for.items():
        target = relmap.get(rid)
        if not target:
            continue
        key = "word/" + target.lstrip("/")
        if key not in items:
            continue
        xml = items[key].decode("utf-8")
        new_xml, n = re.subn(
            r"(<w:instrText[^>]*>)\s*PAGE\s*(</w:instrText>)",
            r"\g<1> PAGE \\* " + fmt + r" \\* MERGEFORMAT \g<2>",
            xml)
        if n:
            items[key] = new_xml.encode("utf-8")
            patched.append(f"{target} -> {fmt} ({n} field)")

    # remove empty pgNumType (cover section artifact)
    docxml2, removed = re.subn(r"<w:pgNumType/>", "", docxml)
    items["word/document.xml"] = docxml2.encode("utf-8")

    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zout:
        for name, data in items.items():
            zout.writestr(name, data)
    print(f"{path}: footers patched={patched} pgNumType removed={removed}")

if __name__ == "__main__":
    for p in sys.argv[1:]:
        patch(p)
