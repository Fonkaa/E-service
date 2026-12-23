import docx
doc = docx.Document(r'c:\Users\hp\Downloads\introduction to system engineering\Adama_EGov_Platform_Master_Report_Final.docx')
h1 = [p.text for p in doc.paragraphs if p.style.name == 'Heading 1']
print(f'Total H1 sections: {len(h1)}')
print(f'Total tables: {len(doc.tables)}')
print('\nAll Heading 1 sections:')
for i, h in enumerate(h1, 1):
    print(f'  {i:2d}. {h}')
