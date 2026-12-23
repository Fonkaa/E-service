import docx
doc = docx.Document(r'c:\Users\hp\Downloads\introduction to system engineering\Adama_EGov_Platform_Restructured_Master_Report.docx')
h1=[p.text for p in doc.paragraphs if p.style.name=='Heading 1']
tables=[p.text for p in doc.paragraphs if p.text.strip().startswith(('Table ','Table A','Table B','Table C','Table D'))]
caps=[p.text for p in doc.paragraphs if p.text.strip().startswith('Figure')]
out=[]
out.append(f'Non-empty paragraphs: {len([p for p in doc.paragraphs if p.text.strip()])}')
out.append(f'Tables: {len(doc.tables)}')
out.append(f'Heading 1: {len(h1)}')
out.append(f'Figure captions: {len(caps)}')
out.append('\nHEADING 1:')
out += ['  '+t for t in h1]
out.append('\nTABLE CAPTIONS:')
out += ['  '+t for t in tables]
out.append('\nFIGURE CAPTIONS:')
out += ['  '+t for t in caps]
open(r'c:\Users\hp\Downloads\introduction to system engineering\verify_restructured.txt','w',encoding='utf-8').write('\n'.join(out))
print('done')
