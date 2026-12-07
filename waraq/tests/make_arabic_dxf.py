"""Writes the two Arabic test drawings: a UTF-8 R2007 DXF and an R2000 DXF in code page 1256."""
import os, sys

LINES = [
    "وثيقة معدلة مناقصة أقلام",
    "لا الإلزامي الآن مبلّغ",
    "مساحة المبنى 1250 م2 (Block A)",
    "مُبَلَّغٌ بِالتَّشْكِيلِ 12345",
    "Room 12 غرفة الاجتماعات",
]
MTEXT = "ملاحظة: جميع الأبعاد بالمليمتر ما لم يذكر خلاف ذلك.\\PCheck on site قبل التنفيذ (rev. 3) بتاريخ 2026-12-07."
STYLES = [("ARIAL", "arial.ttf"), ("SHX", "txt.shx")]

def drawing(version, codepage):
    g = []
    def add(*pairs):
        for code, value in pairs:
            g.append(f"{code:>3}\n{value}")
    add((0, "SECTION"), (2, "HEADER"), (9, "$ACADVER"), (1, version), (9, "$DWGCODEPAGE"), (3, codepage),
        (9, "$INSUNITS"), (70, 4), (0, "ENDSEC"))
    add((0, "SECTION"), (2, "TABLES"), (0, "TABLE"), (2, "STYLE"), (70, len(STYLES)))
    for name, font in STYLES:
        add((0, "STYLE"), (2, name), (70, 0), (40, 0.0), (41, 1.0), (50, 0.0), (71, 0), (42, 5.0), (3, font), (4, ""))
    add((0, "ENDTAB"), (0, "ENDSEC"), (0, "SECTION"), (2, "ENTITIES"))
    def line(x1, y1, x2, y2):
        add((0, "LINE"), (8, "0"), (10, x1), (20, y1), (30, 0), (11, x2), (21, y2), (31, 0))
    def text(x, y, h, s, style):
        add((0, "TEXT"), (8, "0"), (10, x), (20, y), (30, 0), (40, h), (1, s), (7, style))
    for column, (style, _) in enumerate(STYLES):
        x = 10 + column * 150
        text(x, 130, 4, f"TEXT, style {style}", style)
        for i, s in enumerate(LINES):
            text(x, 115 - i * 14, 6, s, style)
        add((0, "MTEXT"), (8, "0"), (10, x), (20, 40), (30, 0), (40, 5), (41, 125), (71, 1), (1, MTEXT), (7, style))
    for a, b, c, d in [(0, 0, 300, 0), (300, 0, 300, 142), (300, 142, 0, 142), (0, 142, 0, 0), (150, 0, 150, 142)]:
        line(a, b, c, d)
    add((0, "ENDSEC"), (0, "EOF"))
    return "\r\n".join("\n".join(g).split("\n")) + "\r\n"

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "arabic_r2007_utf8.dxf"), "wb").write(drawing("AC1021", "ANSI_1256").encode("utf-8"))
# Code page 1256 has no superscript two or tashkil gaps, so every character above must encode.
open(os.path.join(out, "arabic_r2000_cp1256.dxf"), "wb").write(drawing("AC1015", "ANSI_1256").encode("cp1256"))
