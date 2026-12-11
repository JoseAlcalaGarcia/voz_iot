from pydantic import BaseModel, ConfigDict, Field, model_validator
import unicodedata, re
PHRASES={0:['detener','detente','alto','para','parar','stop','detén el vehículo'],1:['avanzar','avanza','avanza hacia adelante','adelante','marcha adelante','mover hacia adelante'],2:['retroceder','retrocede','da marcha atrás','reversa','atrás','marcha atrás'],3:['giro derecha','giro derecha','gira a la derecha','girar a la derecha','gira derecha','giro a la derecha'],4:['giro izquierda','gira a la izquierda','girar a la izquierda','gira izquierda','giro a la izquierda'],5:['rotar derecha','rotar a la derecha','rotar hacia la derecha','rota hacia la derecha','rota a la derecha','rota derecha'],6:['rotar izquierda','rotar a la izquierda','rotar hacia la izquierda','rota hacia la izquierda','rota a la izquierda','rota izquierda'],7:['excava','excavar','baja el brazo','bajar el brazo','cavar'],8:['soltar','soltar la carga','suelta la carga','suelta','sube el brazo','subir el brazo','descargar'],9:['luz','encender la luz','activar la luz','enciende la luz','activa la luz'],10:['sonido','activar el sonido','encender el sonido','activa el sonido','enciende el sonido','toca la bocina']}
# Canonical names and explicit, unambiguous aliases.
NAMES=['DETENER','AVANZAR','RETROCEDER','GIRO_DERECHA','GIRO_IZQUIERDA','ROTAR_DERECHA','ROTAR_IZQUIERDA','EXCAVAR','SOLTAR','LUZ','SONIDO']
EXTRA={1:['avanzar hacia adelante','avanza adelante'],2:['retroceder hacia atras','retrocede hacia atras'],3:['girar derecha','giro hacia la derecha','gira hacia la derecha','girar hacia la derecha'],4:['girar izquierda','giro hacia la izquierda','gira hacia la izquierda','girar hacia la izquierda'],5:['rotacion derecha','rotacion a la derecha'],6:['rotacion izquierda','rotacion a la izquierda'],7:['excaba','excabar'],8:['suelta el contenido','soltar el contenido'],9:['prende la luz','prender la luz'],10:['activar sonido','activa sonido','tocar la bocina']}
for code,name in enumerate(NAMES):
 PHRASES[code]=list(dict.fromkeys([name,*PHRASES[code],*EXTRA.get(code,[])]))
# Finite grammar: exact full phrases, never substring matching.
for side,giro,rota in [('derecha',3,5),('izquierda',4,6)]:
 for prefix in ['giro','gira','girar','dobla','doblar','vuelta','da vuelta','dar vuelta','da una vuelta','dar una vuelta']:
  PHRASES[giro].extend(prefix+' '+join+side for join in ['', 'a la ', 'hacia la ', 'hacia ', 'a '])
 for prefix in ['rota','rotar','rotacion','rotación','rotacion de cabina','gira la cabina','girar la cabina']:
  PHRASES[rota].extend(prefix+' '+join+side for join in ['', 'a la ', 'hacia la ', 'hacia ', 'a '])
PHRASES[1].extend(['marcha hacia adelante','marcha al frente','avanzar al frente','avanza al frente','hacia adelante','marcha adelante'])
PHRASES[2].extend(['marcha hacia atras','hacia atras','marcha en reversa','retroceder en reversa'])
PHRASES[3].extend(['giro derecho','vuelta derecha','gira al lado derecho'])
PHRASES[4].extend(['giro izquierdo','vuelta izquierda','gira al lado izquierdo'])
LIGHT_OFF=[verb+' '+noun for verb in ['apaga','apagar','desactiva','desactivar'] for noun in ['luz','la luz','foco','el foco']]
PHRASES[9].extend(LIGHT_OFF+[verb+' '+noun for verb in ['activa','activar','enciende','encender','prende','prender'] for noun in ['luz','la luz','foco','el foco']])
def normalize(s):
 return ' '.join(re.sub(r'[^a-z0-9 ]',' ',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))).split())
class Proposal(BaseModel):
 model_config=ConfigDict(strict=True,extra='forbid')
 valido:bool
 transcripcion:str=Field(max_length=500)
 codigo:int|None
 duracion_ms:int=Field(ge=0,le=2000)
 @model_validator(mode='after')
 def check(self):
  if self.valido:
   if self.codigo not in PHRASES or normalize(self.transcripcion) not in [normalize(p) for p in PHRASES[self.codigo]] or self.duracion_ms!=(0 if self.codigo==0 else 1000): raise ValueError('Orden no permitida')
  elif self.codigo is not None or self.duracion_ms!=0: raise ValueError('Propuesta inválida inconsistente')
  return self

def from_transcript(t):
 code=next((k for k,v in PHRASES.items() if normalize(t) in map(normalize,v)),None)
 return Proposal(valido=code is not None,transcripcion=t,codigo=code,duracion_ms=1000 if code not in (None,0) else 0)
