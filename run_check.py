import traceback, sys, os
log_path = r'c:\Users\hp\Downloads\introduction to system engineering\error_log.txt'
if os.path.exists(log_path):
    os.remove(log_path)
try:
    exec(open(r'c:\Users\hp\Downloads\introduction to system engineering\build_formatted.py', encoding='utf-8').read())
    print('SUCCESS')
except Exception as e:
    with open(log_path, 'w') as f:
        traceback.print_exc(file=f)
    print('ERROR:', e)
