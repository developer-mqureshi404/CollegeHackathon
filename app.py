import os, sqlite3, secrets, hmac, csv, io
from flask import Flask, request, jsonify, session, send_from_directory, Response
app=Flask(__name__, static_folder='static')
app.secret_key=os.environ.get('SECRET_KEY') or secrets.token_hex(32)
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE='Strict')
DB=os.path.join(os.path.dirname(__file__),'hackathon.db')
def db():
 c=sqlite3.connect(DB,timeout=15); c.row_factory=sqlite3.Row; return c
with db() as c:
 c.execute('CREATE TABLE IF NOT EXISTS registrations(id INTEGER PRIMARY KEY, team TEXT NOT NULL, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL, college TEXT NOT NULL, track TEXT NOT NULL, members TEXT NOT NULL, created TEXT DEFAULT CURRENT_TIMESTAMP)')
@app.get('/')
def home(): return send_from_directory('static','index.html')
@app.get('/<page>')
def page_view(page):
 if page not in {'about','events','challenges','workshops','team','gallery','faq','register','admin'}: return 'Page not found',404
 return send_from_directory('static',page+'.html')
@app.post('/api/register')
def register():
 d=request.get_json(silent=True) or {}; keys=['team','name','email','college','track','members']; vals=[str(d.get(k,'')).strip() for k in keys]; vals[2]=vals[2].lower()
 if any(not v or len(v)>500 for v in vals) or '@' not in vals[2] or vals[4] not in ['AI & ML','Web & App','Open Innovation']: return jsonify(error='Please enter valid details in every field.'),400
 try:
  with db() as c: c.execute('INSERT INTO registrations(team,name,email,college,track,members) VALUES(?,?,?,?,?,?)',vals)
 except sqlite3.IntegrityError: return jsonify(error='This email is already registered.'),409
 return jsonify(message='Registration successful!'),201
@app.post('/api/login')
def login():
 password=os.environ.get('ADMIN_PASSWORD'); d=request.get_json(silent=True) or {}
 if not password or not hmac.compare_digest(str(d.get('password','')),password): return jsonify(error='Invalid credentials or admin password not configured.'),401
 session.clear(); session['admin']=True; return jsonify(message='Signed in')
@app.post('/api/logout')
def logout(): session.clear(); return jsonify(message='Signed out')
@app.get('/api/registrations')
def registrations():
 if not session.get('admin'): return jsonify(error='Unauthorized'),401
 with db() as c: return jsonify([dict(r) for r in c.execute('SELECT * FROM registrations ORDER BY id DESC')])
@app.get('/api/export')
def export():
 if not session.get('admin'): return jsonify(error='Unauthorized'),401
 with db() as c: rows=c.execute('SELECT * FROM registrations').fetchall()
 out=io.StringIO(); w=csv.writer(out); w.writerow(['id','team','name','email','college','track','members','created']); w.writerows([["'"+v if isinstance(v,str) and v.startswith(('=','+','-','@','\t','\r')) else v for v in r] for r in rows]); return Response(out.getvalue(),mimetype='text/csv',headers={'Content-Disposition':'attachment; filename=registrations.csv'})
if __name__=='__main__': app.run(port=5000)
