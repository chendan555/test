# -*- coding: utf-8 -*-
import sys
import os
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Load document
doc = Document('恐怖的海峡_完整中文翻译_含图表.docx')

# Create new document
new_doc = Document()

# Set default font
style = new_doc.styles['Normal']
font = style.font
font.name = '宋体'

# Find the paragraph index where we need to insert Figure B.1
insert_after = 629

# Copy paragraphs and insert Figure B.1 at the right position
for i, para in enumerate(doc.paragraphs):
    p = new_doc.add_paragraph(para.text)
    p.style = para.style
    if para.paragraph_format.first_line_indent:
        p.paragraph_format.first_line_indent = para.paragraph_format.first_line_indent
    if para.paragraph_format.line_spacing:
        p.paragraph_format.line_spacing = para.paragraph_format.line_spacing
    for run in para.runs:
        if p.runs:
            new_run = p.runs[0]
            new_run.font.name = run.font.name or '宋体'
            new_run.font.size = run.font.size or style.font.size
            new_run.bold = run.bold

    if i == insert_after:
        p = new_doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture('charts/figb_1.png', width=Inches(5.0))
        p = new_doc.add_paragraph('图B.1 先敌开火编队比例')
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.size = style.font.size

# Copy tables
for table in doc.tables:
    new_table = new_doc.add_table(rows=0, cols=len(table.columns))
    new_table.style = table.style
    for row in table.rows:
        new_row = new_table.add_row()
        for j, cell in enumerate(row.cells):
            new_row.cells[j].text = cell.text

# Save to new file
new_doc.save('final_output.docx')
print('Figure B.1 inserted successfully!')
