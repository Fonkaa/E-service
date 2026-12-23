import docx, os
path = r'c:\Users\hp\Downloads\introduction to system engineering\Adama_EGov_Complete_Final_Report.docx'
doc = docx.Document(path)
size = os.path.getsize(path)
h1 = [p.text for p in doc.paragraphs if p.style.name == 'Heading 1']
print(f'File size: {size:,} bytes ({size/1024/1024:.2f} MB)')
print(f'Non-empty paragraphs: {len([p for p in doc.paragraphs if p.text.strip()])}')
print(f'Tables: {len(doc.tables)}')
print(f'Heading 1 count: {len(h1)}')
print('\nAll Heading 1 sections:')
for i, h in enumerate(h1, 1):
    print(f'  {i:2d}. {h}')
