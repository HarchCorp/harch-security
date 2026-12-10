import re, glob
from docx import Document

for path in sorted(glob.glob('/home/z/my-project/download/Harch_Security_0*.docx')):
    name = path.split('/')[-1]
    doc = Document(path)
    headings = {}
    for p in doc.paragraphs:
        s = p.style.name if p.style else ''
        if s.startswith('Heading'):
            headings[s] = headings.get(s, 0) + 1
    n_tables = len(doc.tables)
    # collect all text incl. tables
    texts = [p.text for p in doc.paragraphs]
    for t in doc.tables:
        for row in t.rows:
            for cell in row.cells:
                texts.append(cell.text)
    all_text = '\n'.join(texts)
    bad = {}
    for marker in ['TODO', 'XXX', 'NaN', 'undefined', '**', '|---', '待补充', '略', '（完）', '## ']:
        n = all_text.count(marker)
        if n:
            bad[marker] = n
    ph = len(re.findall(r'【[^】]*】', all_text))
    print(f"{name}: paragraphs={len(doc.paragraphs)} tables={n_tables} headings={headings}")
    print(f"   placeholders(【】)={ph} bad-markers={bad if bad else 'NONE'} chars={len(all_text)}")
