from docx import Document

path = r"C:\Users\hyfan\Downloads\人民红军战区机制 (1).docx"
out = r"C:\Users\hyfan\Documents\Paradox Interactive\Hearts of Iron IV\mod\on_the_meridian\spec_extract.txt"

doc = Document(path)

lines = []
lines.append("=== PARAGRAPHS ===")
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if t:
        lines.append(f"[{i}] ({p.style.name}) {t}")

lines.append("")
lines.append("=== TABLES ===")
for ti, table in enumerate(doc.tables):
    lines.append(f"--- Table {ti} ({len(table.rows)}x{len(table.columns)}) ---")
    for row in table.rows:
        cells = [c.text.strip().replace("\n", " / ") for c in row.cells]
        lines.append(" | ".join(cells))

with open(out, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("written", out, len(lines), "lines")
