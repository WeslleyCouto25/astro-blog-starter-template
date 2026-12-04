"""Servidor local de demonstração. Não usar para dados reais em produção."""
import os,json,sqlite3,secrets,hashlib,hmac,time,re
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from http.cookies import SimpleCookie
from urllib.parse import urlparse
from contextlib import closing
ROOT=Path(__file__).resolve().parent; DB=Path(os.environ.get('DATA_PATH',str(ROOT/'data'/'portal.sqlite3'))); DB.parent.mkdir(parents=True,exist_ok=True)
PORT=int(os.environ.get('PORT','8000')); HOST=os.environ.get('BIND_HOST','127.0.0.1'); SECURE=os.environ.get('COOKIE_SECURE')=='1'; ORIGIN=os.environ.get('SITE_ORIGIN',f'http://localhost:{PORT}')
def dbopen():
 d=sqlite3.connect(DB,timeout=10);d.row_factory=sqlite3.Row;d.execute('PRAGMA foreign_keys=ON');return d
def init():
 with closing(dbopen()) as d,d:
  d.executescript('''CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,name TEXT NOT NULL,email TEXT UNIQUE NOT NULL,profile TEXT NOT NULL,salt TEXT NOT NULL,pwhash TEXT NOT NULL);CREATE TABLE IF NOT EXISTS sessions(token TEXT PRIMARY KEY,user_id INTEGER REFERENCES users(id),expires INTEGER);CREATE TABLE IF NOT EXISTS leads(id TEXT PRIMARY KEY,user_id INTEGER REFERENCES users(id),name TEXT,email TEXT,profile TEXT,course TEXT,deadline TEXT,service TEXT,message TEXT,consent TEXT,status TEXT DEFAULT 'Recebida',created TEXT DEFAULT CURRENT_TIMESTAMP);CREATE TABLE IF NOT EXISTS limits(k TEXT PRIMARY KEY,w INTEGER,n INTEGER);''')
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def pw(s,salt):return hashlib.pbkdf2_hmac('sha256',s.encode(),bytes.fromhex(salt),600000).hex()
def val(d,k,n=100,req=True):
 s=d.get(k,'');
 if not isinstance(s,str) or len(s)>n or (req and not s.strip()):raise ValueError('Campo inválido: '+k)
 return s.strip()
def mail(d):
 s=val(d,'email',150).lower()
 if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',s):raise ValueError('E-mail inválido.')
 return s
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=str(ROOT/'public'),**kw)
 def end_headers(self):
  self.send_header('X-Content-Type-Options','nosniff');self.send_header('Referrer-Policy','strict-origin-when-cross-origin');self.send_header('X-Frame-Options','DENY');super().end_headers()
 def list_directory(self,path):self.send_error(404);return None
 def reply(self,status,data,cookie=None):
  b=json.dumps(data,ensure_ascii=False).encode();self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8');self.send_header('Content-Length',str(len(b)));self.send_header('Cache-Control','no-store')
  if cookie:self.send_header('Set-Cookie',cookie)
  self.end_headers();self.wfile.write(b)
 def token(self):
  try:
   c=SimpleCookie();c.load(self.headers.get('Cookie',''));return c['rep_session'].value if 'rep_session' in c else ''
  except:return ''
 def cookie(self,t,age):return f'rep_session={t}; Path=/; HttpOnly; SameSite=Strict; Max-Age={age}'+('; Secure' if SECURE else '')
 def current(self,d):return d.execute('SELECT u.* FROM users u JOIN sessions s ON s.user_id=u.id WHERE s.token=? AND s.expires>?',(sha(self.token()),int(time.time()))).fetchone()
 def session(self,d,uid):
  t=secrets.token_urlsafe(32);d.execute('DELETE FROM sessions WHERE expires<=?',(int(time.time()),));d.execute('INSERT INTO sessions VALUES(?,?,?)',(sha(t),uid,int(time.time())+43200));return self.cookie(t,43200)
 def do_GET(self):
  if urlparse(self.path).path=='/api/me':
   with closing(dbopen()) as d:
    u=self.current(d)
    if not u:return self.reply(401,{'error':'Entre na conta.'})
    rows=d.execute('SELECT service,course,status,created FROM leads WHERE user_id=? ORDER BY created DESC',(u['id'],)).fetchall();return self.reply(200,{'name':u['name'],'profile':u['profile'],'requests':[dict(x) for x in rows]})
  if self.path.startswith('/api/'):return self.reply(404,{'error':'Rota inexistente.'})
  return super().do_GET()
 def do_POST(self):
  path=urlparse(self.path).path
  if path not in ['/api/leads','/api/register','/api/login','/api/logout']:return self.reply(404,{'error':'Rota inexistente.'})
  allowed={ORIGIN} if SECURE else {ORIGIN,f'http://127.0.0.1:{PORT}',f'http://localhost:{PORT}'}
  if self.headers.get('Origin') and self.headers['Origin'] not in allowed:return self.reply(403,{'error':'Origem inválida.'})
  if self.headers.get('Sec-Fetch-Site') not in (None,'same-origin','none'):return self.reply(403,{'error':'Origem inválida.'})
  if self.headers.get('Content-Type','').split(';')[0]!='application/json':return self.reply(415,{'error':'Envie JSON.'})
  try:
   n=int(self.headers.get('Content-Length','0'))
   if not 0<n<=16384:raise ValueError('Tamanho inválido.')
   j=json.loads(self.rfile.read(n));
   if not isinstance(j,dict):raise ValueError('Dados inválidos.')
   with closing(dbopen()) as d,d:
    k=sha(self.client_address[0]+path);w=int(time.time())//600;r=d.execute('SELECT * FROM limits WHERE k=?',(k,)).fetchone();count=r['n']+1 if r and r['w']==w else 1;d.execute('INSERT INTO limits VALUES(?,?,?) ON CONFLICT(k) DO UPDATE SET w=excluded.w,n=excluded.n',(k,w,count));d.commit()
    if count> (8 if path in ['/api/register','/api/login'] else 15):return self.reply(429,{'error':'Muitas tentativas. Tente depois.'})
    if path=='/api/logout':
     d.execute('DELETE FROM sessions WHERE token=?',(sha(self.token()),));d.commit();return self.reply(200,{'message':'Sessão encerrada.'},self.cookie('',0))
    if path=='/api/leads':
     name=val(j,'name');email=mail(j);profile=val(j,'profile');course=val(j,'course');deadline=val(j,'deadline',10,False);service=val(j,'service');message=val(j,'message',2000)
     if profile not in ('Estudante','Empresa','Instituição de ensino') or service not in ('Orientação da escrita','Revisão de texto próprio','Organização e planejamento','Gestão de estágios reais') or j.get('consent')!='yes':raise ValueError('Revise opções e consentimento.')
     if deadline:
      import datetime
      datetime.date.fromisoformat(deadline)
     u=self.current(d);ref=secrets.token_hex(8);d.execute('INSERT INTO leads(id,user_id,name,email,profile,course,deadline,service,message,consent) VALUES(?,?,?,?,?,?,?,?,?,?)',(ref,u['id'] if u else None,name,email,profile,course,deadline,service,message,'v0.1-yes'));d.commit();return self.reply(201,{'message':f'Solicitação registrada neste servidor. Protocolo: {ref}. Nenhum e-mail automático foi enviado.'})
    email=mail(j);password=j.get('password','')
    if not isinstance(password,str) or not 12<=len(password)<=128:raise ValueError('Senha de 12 a 128 caracteres.')
    if path=='/api/register':
     name=val(j,'name');profile=val(j,'profile');salt=secrets.token_hex(16)
     if profile not in ('Estudante','Empresa') or j.get('consent')!='yes':raise ValueError('Revise perfil e consentimento.')
     try:cur=d.execute('INSERT INTO users(name,email,profile,salt,pwhash) VALUES(?,?,?,?,?)',(name,email,profile,salt,pw(password,salt)))
     except sqlite3.IntegrityError:return self.reply(409,{'error':'Não foi possível cadastrar. Tente entrar.'})
     c=self.session(d,cur.lastrowid);d.commit();return self.reply(201,{'message':'Conta de teste criada.'},c)
    u=d.execute('SELECT * FROM users WHERE email=?',(email,)).fetchone();expected=pw(password,u['salt'] if u else '0'*32)
    if not u or not hmac.compare_digest(u['pwhash'],expected):return self.reply(401,{'error':'E-mail ou senha incorretos.'})
    c=self.session(d,u['id']);d.commit();return self.reply(200,{'message':'Acesso realizado.'},c)
  except (ValueError,TypeError,UnicodeError) as ex:return self.reply(400,{'error':str(ex)})
  except sqlite3.Error:return self.reply(500,{'error':'Erro no armazenamento.'})
if __name__=='__main__':
 init();print(f'Portal em http://{HOST}:{PORT}',flush=True);ThreadingHTTPServer((HOST,PORT),Handler).serve_forever()
