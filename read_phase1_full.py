import docx, sys
doc = docx.Document(r'c:\Users\hp\Downloads\introduction to system engineering\Phase1_Report_Adama_EGov_Platform.docx')
out = []
for i, para in enumerate(doc.paragraphs):
    out.append(f'[{i}] STYLE={para.style.name!r} | {para.text}')
# also capture tables
for t_idx, table in enumerate(doc.tables):
    out.append(f'\n--- TABLE {t_idx} ---')
    for r_idx, row in enumerate(table.rows):
        cells = [cell.text.replace('\n', ' ') for cell in row.cells]
        out.append(f'  ROW {r_idx}: {cells}')
with open(r'c:\Users\hp\Downloads\introduction to system engineering\phase1_content.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print('Done. Total paragraphs:', len(doc.paragraphs), '| Total tables:', len(doc.tables))
