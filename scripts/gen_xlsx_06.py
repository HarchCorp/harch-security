#!/usr/bin/env python3
# gen_xlsx_06.py — Harch Security Phase-1 SEO 关键词聚类框架
import sys, json
sys.path.insert(0, '/home/z/my-project/skills/xlsx/templates')
from base import *  # noqa
from openpyxl import Workbook

R = json.load(open('/home/z/my-project/research/06_seo_keywords.json'))
clusters = R['clusters']
mapping = R['page_mapping']

wb = Workbook()

def write_block(ws, start_row, headers, rows, number_cols=()):
    last_col = len(headers) + 1
    for ci, h in enumerate(headers, start=2):
        ws.cell(row=start_row, column=ci, value=h)
    style_header_row(ws, row_num=start_row, col_start=2, col_end=last_col)
    for i, row in enumerate(rows):
        rn = start_row + 1 + i
        for ci, v in enumerate(row, start=2):
            ws.cell(row=rn, column=ci, value=v)
        style_data_row(ws, row_num=rn, col_start=2, col_end=last_col, row_index=i)
        for ci in number_cols:
            ws.cell(row=rn, column=ci).alignment = align_number()
    return start_row + 1 + len(rows)

# ── Sheet 1: 方法论与扩展计划 ──
ws = wb.active
ws.title = "方法论与扩展计划"
setup_sheet(ws, title="SEO 关键词体系 — 方法论与 5,000 词扩展计划", last_col=3)
r = write_block(ws, 4, ["#", "方法论步骤（英文原文）"],
                [[i + 1, t] for i, t in enumerate(R['methodology'])])
r += 1
ws.cell(row=r, column=2, value="扩展至约 5,000 关键词的六步计划（英文原文）").font = font_subheader()
r += 1
r = write_block(ws, r, ["#", "扩展步骤（英文原文）"],
                [[i + 1, t] for i, t in enumerate(R['expansion_plan'])])
r += 2
disc = R['meta'].get('estimate_disclaimer', '')
ws.cell(row=r, column=2, value="估算声明：" + str(disc))
ws.cell(row=r, column=2).font = font_caption()
auto_fit_columns(ws, min_width=8, max_width=90, header_row=4, data_start_row=5)
ws.freeze_panes = 'B5'

# ── Sheet 2: 聚类清单 ──
ws2 = wb.create_sheet("聚类清单")
setup_sheet(ws2, title=f"关键词聚类清单（{len(clusters)} 组）", last_col=11)
rows = []
for c in clusters:
    rows.append([c['id'], c['name_en'], c['name_fr'], c['intent'],
                 c['target_page_type'], c['ia_section'], c['priority'],
                 c['est_volume_band'], c['competition_band'],
                 len(c.get('keywords_en', [])), len(c.get('keywords_fr', []))])
write_block(ws2, 4,
    ["ID", "聚类名 EN", "聚类名 FR", "意图", "目标页型", "IA 板块",
     "优先级", "估算量级*", "竞争度*", "EN 词数", "FR 词数"],
    rows, number_cols=(8, 11, 12))
r2 = 4 + 1 + len(rows) + 1
ws2.cell(row=r2, column=2, value="* 估算量级/竞争度均为 ESTIMATE 区间判断，非实测数据；实测需 Phase 2 工具接入。")
ws2.cell(row=r2, column=2).font = font_caption()
auto_fit_columns(ws2, min_width=6, max_width=36, header_row=4, data_start_row=5)
ws2.freeze_panes = 'D5'

# ── Sheet 3: 关键词明细 ──
ws3 = wb.create_sheet("关键词明细")
setup_sheet(ws3, title="代表性种子关键词明细（按聚类展开）", last_col=7)
kw_rows = []
for c in clusters:
    for kw in c.get('keywords_en', []):
        kw_rows.append([c['id'], c['name_en'], "EN", kw, c['intent'], c['target_page_type']])
    for kw in c.get('keywords_fr', []):
        kw_rows.append([c['id'], c['name_fr'], "FR", kw, c['intent'], c['target_page_type']])
write_block(ws3, 4, ["聚类 ID", "聚类名", "语言", "关键词", "意图", "目标页型"], kw_rows)
r3 = 4 + 1 + len(kw_rows) + 1
ws3.cell(row=r3, column=2, value=f"共 {len(kw_rows)} 条代表性关键词（EN {sum(len(c.get('keywords_en', [])) for c in clusters)} / FR {sum(len(c.get('keywords_fr', [])) for c in clusters)}）；FR 关键词为原生法语搜索措辞。")
ws3.cell(row=r3, column=2).font = font_caption()
auto_fit_columns(ws3, min_width=6, max_width=50, header_row=4, data_start_row=5)
ws3.freeze_panes = 'C5'

# ── Sheet 4: 页面映射 ──
ws4 = wb.create_sheet("页面映射")
setup_sheet(ws4, title="聚类 → 站点板块映射（一对一部所有权）", last_col=5)
rows = []
for m in mapping:
    ids = m.get('clusters', [])
    rows.append([m['ia_section'], m['page_type'],
                 ", ".join(ids) if isinstance(ids, list) else str(ids),
                 len(ids) if isinstance(ids, list) else 0,
                 m.get('notes', '')])
write_block(ws4, 4, ["IA 板块", "页型", "聚类 ID", "聚类数", "备注（英文原文）"], rows, number_cols=(5,))
auto_fit_columns(ws4, min_width=8, max_width=70, header_row=4, data_start_row=5)
ws4.freeze_panes = 'B5'

wb.properties.creator = "Z.ai"
out = '/home/z/my-project/download/Harch_Security_06_SEO关键词聚类.xlsx'
wb.save(out)
print("WROTE", out, "| clusters:", len(clusters), "| keywords:", len(kw_rows), "| mapping rows:", len(rows))
