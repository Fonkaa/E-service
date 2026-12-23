import traceback, os
log = r'c:\Users\hp\Downloads\introduction to system engineering\phase4_error.txt'
if os.path.exists(log): os.remove(log)
try:
    code = open(r'c:\Users\hp\Downloads\introduction to system engineering\build_phase4.py', encoding='utf-8').read()
    compiled = compile(code, 'build_phase4.py', 'exec')
    exec(compiled)
    print('ALL DONE')
except SyntaxError as e:
    msg = f'SyntaxError at line {e.lineno}: {e.msg}\n{e.text}'
    print(msg)
    with open(log, 'w') as f: f.write(msg)
except Exception as e:
    with open(log, 'w') as f: traceback.print_exc(file=f)
    print('RUNTIME ERROR:', e)
