import docx
doc = docx.Document(r'c:\Users\hp\Downloads\introduction to system engineering\Phase1_Report_Adama_EGov_Platform.docx')
for i, para in enumerate(doc.paragraphs):
    print(f'[{i}] STYLE={para.style.name!r} | {para.text}')
