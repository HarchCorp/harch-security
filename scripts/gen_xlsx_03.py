#!/usr/bin/env python3
# gen_xlsx_03.py — Harch Security Phase-1 站点地图（≤200 页/语言）
import sys, json
sys.path.insert(0, '/home/z/my-project/skills/xlsx/templates')
from base import *  # noqa
from openpyxl import Workbook
from openpyxl.utils import get_column_letter

R = json.load(open('/home/z/my-project/research/03_sitemap.json'))
pages = R['pages']
sections = R['sections']
totals = R['totals']

wb = Workbook()

def write_block(ws, start_row, headers, rows, widths=None, number_cols=()):
    """Write one table block starting at start_row (header at start_row). Returns next free row."""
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

# ── Sheet 1: 架构总览 ──
ws = wb.active
ws.title = "架构总览"
setup_sheet(ws, title="Harch Security 站点地图 v1 — 架构总览", last_col=5)
r = write_block(ws, 4,
    ["板块", "Slug", "页面数", "用途"],
    [[s['name'], s['slug'], s['page_count'], s['purpose']] for s in sections],
    number_cols=(4,))
# totals line
tot_row = r + 1
ws.cell(row=tot_row, column=2, value="合计（EN 树，FR 1:1 镜像）")
ws.cell(row=tot_row, column=4, value=sum(s['page_count'] for s in sections))
style_total_row(ws, row_num=tot_row, col_start=2, col_end=5)
ws.cell(row=tot_row, column=4).alignment = align_number()
# notes block
note_row = tot_row + 2
notes = R['meta'].get('notes', [])
ws.cell(row=note_row, column=2, value="备注：Insights 行为上线时计划的槽位页；未来动态文章不计入；公司事实字段一律 TBD-FROM-CLIENT（以【待创始人确认】呈现）。")
ws.cell(row=note_row, column=2).font = font_caption()
ws.cell(row=note_row + 1, column=2, value=f"EN 页面数：{R['meta']['en_page_count']} · FR 镜像：{R['meta']['fr_page_count']} · 源底稿：research/03_sitemap.json")
ws.cell(row=note_row + 1, column=2).font = font_caption()
auto_fit_columns(ws, min_width=8, max_width=60, header_row=4, data_start_row=5)
ws.freeze_panes = 'B5'

# ── Sheet 2: 页面清单 ──
ws2 = wb.create_sheet("页面清单")
headers = ["ID", "路径 EN", "路径 FR", "标题 EN", "标题 FR", "类型", "父页",
           "受众", "旅程阶段", "关键词聚类", "优先级", "页面用途", "主 CTA", "备注"]
setup_sheet(ws2, title="页面清单（166 页 × EN/FR 镜像）", last_col=len(headers) + 1)
rows = []
for p in pages:
    rows.append([p['id'], p['path_en'], p['path_fr'], p['title_en'], p['title_fr'],
                 p['type'], p.get('parent', ''), p.get('persona', ''),
                 p.get('journey_stage', ''), p.get('keyword_cluster', ''),
                 p.get('priority'), p.get('purpose', ''), p.get('primary_cta', ''),
                 p.get('notes', '')])
write_block(ws2, 4, headers, rows, number_cols=(2,))
# freeze header + ID column
auto_fit_columns(ws2, min_width=6, max_width=44, header_row=4, data_start_row=5)
ws2.freeze_panes = 'D5'

# ── Sheet 3: IA 原则与 URL 规则 ──
ws3 = wb.create_sheet("IA原则与URL规则")
setup_sheet(ws3, title="信息架构原则与 URL 规则", last_col=3)
r = write_block(ws3, 4, ["#", "IA 原则（英文原文）"],
                [[i + 1, t] for i, t in enumerate(R['principles'])])
r += 1
ws.cell(row=r, column=2, value="URL 规则（英文原文）").font = font_subheader()
r += 1
r = write_block(ws3, r, ["#", "URL 规则（英文原文）"],
                [[i + 1, t] for i, t in enumerate(R['url_rules'])])
r += 1
ws.cell(row=r, column=2, value="按类型分布 / 按优先级分布").font = font_subheader()
r += 1
r = write_block(ws3, r, ["类型", "页面数"], [[k, v] for k, v in totals['by_type'].items()], number_cols=(3,))
r += 1
r = write_block(ws3, r, ["优先级", "页面数"], [[k, v] for k, v in totals['by_priority'].items()], number_cols=(3,))
auto_fit_columns(ws3, min_width=8, max_width=80, header_row=4, data_start_row=5)

# ── Sheet 4: Review（交叉校验） ──
ws4 = wb.create_sheet("Review")
ws4.sheet_properties.tabColor = "FFC000"
setup_sheet(ws4, title="Review — 交叉校验", last_col=5)
checks = [
    ["页面行数", len(pages), "=COUNTA(页面清单!B5:B5000)", None],
    ["板块合计", sum(s['page_count'] for s in sections), "=SUM(架构总览!D5:D13)", None],
    ["en_total 与行数一致", totals['en_total'], len(pages), None],
]
hdr_row = 4
for ci, h in enumerate(["校验项", "期望", "实际（公式）", "状态"], start=2):
    ws4.cell(row=hdr_row, column=ci, value=h)
style_header_row(ws4, row_num=hdr_row, col_start=2, col_end=5)
for i, (name, expected, actual_formula, _) in enumerate(checks):
    rn = 5 + i
    ws4.cell(row=rn, column=2, value=name)
    ws4.cell(row=rn, column=3, value=expected)
    ws4.cell(row=rn, column=4, value=actual_formula)
    ws4.cell(row=rn, column=5, value=f'=IF(C{rn}=D{rn},"PASS","FAIL")')
    style_data_row(ws4, row_num=rn, col_start=2, col_end=5, row_index=i)
auto_fit_columns(ws4, min_width=10, max_width=40, header_row=4, data_start_row=5)

wb.properties.creator = "Z.ai"
out = '/home/z/my-project/download/Harch_Security_03_站点地图.xlsx'
wb.save(out)
print("WROTE", out, "| pages:", len(pages), "| sections:", len(sections))
