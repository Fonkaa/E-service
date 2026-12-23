import traceback, os, sys
log = r'c:\Users\hp\Downloads\introduction to system engineering\phase3_error.txt'
if os.path.exists(log): os.remove(log)
try:
    code = open(r'c:\Users\hp\Downloads\introduction to system engineering\build_phase3.py',encoding='utf-8').read()
    compiled = compile(code, 'build_phase3.py', 'exec')
    exec(compiled)
    print('ALL DONE - SUCCESS')
except SyntaxError as e:
    msg = f'SyntaxError at line {e.lineno}: {e.msg}\n{e.text}'
    print(msg)
    with open(log,'w') as f: f.write(msg)
except Exception as e:
    with open(log,'w') as f: traceback.print_exc(file=f)
    print('RUNTIME ERROR:', e)
