import docx, os
doc = docx.Document(r'c:\Users\hp\Downloads\introduction to system engineering\Adama_EGovernment_Platform_P1_P2_P3_P4_Master_Report.docx')

# Count paragraphs, headings, tables
h1s, h2s, h3s, tables_titles, body_paras = [], [], [], [], []
for p in doc.paragraphs:
    if p.style.name == 'Heading 1':
        h1s.append(p.text)
    elif p.style.name == 'Heading 2':
        h2s.append(p.text)
    elif p.style.name == 'Heading 3':
        h3s.append(p.text)
    elif p.text.strip().startswith('Table '):
        tables_titles.append(p.text.strip())
    elif p.text.strip():
        body_paras.append(p.text.strip()[:80])

out = []
out.append(f'=== DOCUMENT STATISTICS ===')
out.append(f'Total paragraphs (non-empty): {len([p for p in doc.paragraphs if p.text.strip()])}')
out.append(f'Total tables: {len(doc.tables)}')
out.append(f'Heading 1 count: {len(h1s)}')
out.append(f'Heading 2 count: {len(h2s)}')
out.append(f'Heading 3 count: {len(h3s)}')
out.append('')
out.append('=== HEADING 1 LIST ===')
for i,h in enumerate(h1s):
    out.append(f'  {i+1}. {h}')
out.append('')
out.append('=== HEADING 2 LIST ===')
for h in h2s:
    out.append(f'  - {h}')
out.append('')
out.append('=== TABLE CAPTIONS ===')
for t in tables_titles:
    out.append(f'  {t}')
out.append('')
out.append('=== FIRST 60 BODY PARAGRAPHS (first 80 chars) ===')
for p in body_paras[:60]:
    out.append(f'  {p}')

with open(r'c:\Users\hp\Downloads\introduction to system engineering\report_review.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print('Done.')
