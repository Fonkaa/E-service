import docx, zipfile
path=r'c:\Users\hp\Downloads\introduction to system engineering\Adama_EGov_Platform_Master_Report_Final.docx'
doc=docx.Document(path)
xml=zipfile.ZipFile(path).read('word/document.xml').decode('utf-8',errors='ignore')
out=[]
out.append(f'Non-empty paragraphs: {len([p for p in doc.paragraphs if p.text.strip()])}')
out.append(f'Tables: {len(doc.tables)}')
out.append(f'TOC instr occurrences: {xml.count(" TOC ")}')
out.append(f'PAGEREF instr occurrences: {xml.count("PAGEREF CapRef")}')
out.append(f'bookmarkStart occurrences: {xml.count("<w:bookmarkStart")}')
bad=[p.text for p in doc.paragraphs if p.text.strip().startswith('1. 1.')]
out.append(f'Double-numbering paragraphs (0 expected): {len(bad)}')
fin=xml.count('Finance Office role')+xml.count('Citizen, Finance Office')
out.append(f'Finance-role inconsistency strings (0 expected): {fin}')
out.append(f'Job-seeker sample profile PDF mentions: {xml.count("sample profile PDF")}')
out.append(f'Double-submit CSRF mentions: {xml.count("double-submit")}')
out.append(f'References pending-confirmation note: {xml.count("No year or URL has been invented")}')
open(r'c:\Users\hp\Downloads\introduction to system engineering\verify_final.txt','w',encoding='utf-8').write('\n'.join(out))
print('ok')
