import requests
s = requests.Session()
r = s.post('http://127.0.0.1:5000/login', json={'email':'tanwar72099@gmail.com','password':'DocuFluxr@2026'})
print('POST /login', r.status_code)
print('Set-Cookie header:', r.headers.get('Set-Cookie'))
print('Body:', r.text)

r2 = s.get('http://127.0.0.1:5000/me')
print('\nGET /me', r2.status_code)
print('Body:', r2.text)

# Also hit debug/session
r3 = s.get('http://127.0.0.1:5000/debug/session')
print('\nGET /debug/session', r3.status_code)
print('Body:', r3.text)
