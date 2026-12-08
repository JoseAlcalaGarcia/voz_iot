import os,secrets,time,io,wave,math,struct,asyncio
from collections import deque
from typing import Literal
from dotenv import load_dotenv
from fastapi import FastAPI,UploadFile,File,Form,HTTPException,Depends,Request
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from schemas import Proposal
from providers import interpret
load_dotenv(); app=FastAPI(title='Voice IoT'); attempts=deque(); bearer=HTTPBearer(); lock=asyncio.Lock()
app.add_middleware(CORSMiddleware,allow_origins=os.getenv('CORS_ORIGINS','http://localhost:8001').split(','),allow_methods=['POST'],allow_headers=['Authorization','Content-Type'])
@app.middleware('http')
async def size(request:Request,call_next):
 if request.method=='POST':
  from starlette.responses import JSONResponse
  try: n=int(request.headers.get('content-length','-1'))
  except ValueError: n=-1
  if not 0<n<=2100000:return JSONResponse({'detail':'Tamaño no permitido'},413)
 return await call_next(request)
def auth(c:HTTPAuthorizationCredentials=Depends(bearer)):
 token=os.getenv('VOICE_TOKEN','')
 if len(token)<24 or not secrets.compare_digest(c.credentials,token):raise HTTPException(401,'No autorizado')
@app.post('/voice/interpret',response_model=Proposal,dependencies=[Depends(auth)])
async def voice(audio:UploadFile=File(...),provider:Literal['gemini','groq']=Form(...)):
 now=time.monotonic()
 while attempts and now-attempts[0]>60:attempts.popleft()
 if len(attempts)>=5 or lock.locked():raise HTTPException(429,'Límite local; espera')
 attempts.append(now)
 try:
  data=await audio.read(2000001)
 finally: await audio.close()
 if len(data)>2000000 or audio.content_type!='audio/wav':raise HTTPException(415,'Solo WAV hasta 2 MB')
 try:
  with wave.open(io.BytesIO(data)) as w:
   n=w.getnframes();rate=w.getframerate()
   if w.getnchannels()!=1 or w.getsampwidth()!=2 or rate!=16000 or not 0<n<=128000:raise ValueError()
   raw=w.readframes(n);samples=struct.unpack('<'+'h'*n,raw)
   if math.sqrt(sum(x*x for x in samples)/n)<100: return Proposal(valido=False,transcripcion='',codigo=None,duracion_ms=0)
 except Exception:raise HTTPException(422,'Audio inválido')
 async with lock:
  try: result=await asyncio.to_thread(interpret,provider,data);return Proposal.model_validate_json(result)
  except Exception as e:
   if getattr(e,'status_code',getattr(e,'code',0))==429:raise HTTPException(429,'Cuota agotada; no se cambia de plan')
   if isinstance(e,ValueError):return Proposal(valido=False,transcripcion='',codigo=None,duracion_ms=0)
   raise HTTPException(502,'Proveedor no disponible o configuración incorrecta')
app.mount('/',StaticFiles(directory=Path(__file__).resolve().parents[1]/'frontend',html=True),name='frontend')
