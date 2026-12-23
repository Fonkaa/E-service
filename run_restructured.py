import traceback, os
log = r'c:\Users\hp\Downloads\introduction to system engineering\restructured_error.txt'
if os.path.exists(log): os.remove(log)
try:
    code = open(r'c:\Users\hp\Downloads\introduction to system engineering\build_restructured.py', encoding='utf-8').read()
    exec(compile(code, 'build_restructured.py', 'exec'))
    print('ALL DONE')
except SyntaxError as e:
    msg = f'SyntaxError line {e.lineno}: {e.msg}\n{e.text}'
    print(msg); open(log,'w').write(msg)
except Exception as e:
    open(log,'w').write(traceback.format_exc())
    print('RUNTIME ERROR:', e)
