# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
import sys
import os

sys.stdout.reconfigure(encoding='utf-8')

# Load the complete translation document
doc = Document('恐怖的海峡_完整中文翻译.docx')

# Chart insertion points - we'll find these paragraphs and insert charts after them
chart_locations = {
    '图2.1': 'charts/fig2_1.png',
    '图3.1': 'charts/fig3_1.png',
    '图3.2': 'charts/fig3_2.png',
    '图3.3': 'charts/fig3_3.png',
    '图3.4': 'charts/fig3_4.png',
    '图3.5': 'charts/fig3_5.png',
    '图B.1': 'charts/figb_1.png',
    '图B.2': 'charts/figb_2.png',
    '图B.3': 'charts/figb_3.png',
    '图B.4': 'charts/figb_4.png',
}

# Find paragraphs that mention figures and insert charts after them
insertions = []

for i, para in enumerate(doc.paragraphs):
    text = para.text
    for fig_key, fig_path in chart_locations.items():
        if fig_key in text and os.path.exists(fig_path):
            insertions.append((i, fig_key, fig_path))

# Insert charts in reverse order to maintain correct indices
insertions.reverse()

for para_idx, fig_key, fig_path in insertions:
    # Add chart after the paragraph that mentions the figure
    # We need to add a new paragraph with the image
    # Since python-docx doesn't directly support inserting at specific positions easily,
    # we'll create a new document with the charts inserted

    pass

# Since direct insertion is complex, let's create a new document with charts
print("Creating new document with charts inserted...")

new_doc = Document()

# Set default font
style = new_doc.styles['Normal']
font = style.font
font.name = '宋体'
font.size = Pt(11)

# Track which charts we've already inserted
inserted_charts = set()

# Copy content and insert charts
for i, para in enumerate(doc.paragraphs):
    # Add the paragraph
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
            new_run.font.size = run.font.size or Pt(11)
            new_run.bold = run.bold

    # Check if this paragraph mentions a figure and we haven't inserted it yet
    text = para.text
    for fig_key, fig_path in chart_locations.items():
        if fig_key in text and fig_key not in inserted_charts and os.path.exists(fig_path):
            # Insert chart after this paragraph
            p = new_doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run()
            run.add_picture(fig_path, width=Inches(5.5))
            inserted_charts.add(fig_key)
            print(f"  Inserted {fig_key}")

# Also copy tables
for table in doc.tables:
    new_table = new_doc.add_table(rows=0, cols=len(table.columns))
    new_table.style = table.style
    for row in table.rows:
        new_row = new_table.add_row()
        for j, cell in enumerate(row.cells):
            new_row.cells[j].text = cell.text

# Save the document with charts
output_path = '恐怖的海峡_完整中文翻译_含图表.docx'
new_doc.save(output_path)
print(f"\nDocument saved: {output_path}")
print(f"Total charts inserted: {len(inserted_charts)}")
