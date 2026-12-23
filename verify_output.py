from docx import Document
doc = Document(r'c:\Users\hp\Downloads\introduction to system engineering\Combined_Phase1_Phase2_Adama_EGov_Platform.docx')
paras = [p for p in doc.paragraphs if p.text.strip()]
h1 = [p.text for p in doc.paragraphs if p.style.name == 'Heading 1']
h2 = [p.text for p in doc.paragraphs if p.style.name == 'Heading 2']
print(f'Non-empty paragraphs : {len(paras)}')
print(f'Tables               : {len(doc.tables)}')
print(f'Heading 1 count      : {len(h1)}')
print(f'Heading 2 count      : {len(h2)}')
print('\nHeading 1 list:')
for h in h1:
    print(' ', h)
