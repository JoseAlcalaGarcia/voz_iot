from pydantic import BaseModel, ConfigDict, Field, model_validator
import unicodedata, re
PHRASES={0:['detener','detente','alto','para','parar','stop','detén el vehículo'],1:['avanzar','avanza','avanza hacia adelante','adelante','marcha adelante','mover hacia adelante'],2:['retroceder','retrocede','da marcha atrás','reversa','atrás','marcha atrás'],3:['giro derecha','giro derecha','gira a la derecha','girar a la derecha','gira derecha','giro a la derecha'],4:['giro izquierda','gira a la izquierda','girar a la izquierda','gira izquierda','giro a la izquierda'],5:['rotar derecha','rotar a la derecha','rotar hacia la derecha','rota hacia la derecha','rota a la derecha','rota derecha'],6:['rotar izquierda','rotar a la izquierda','rotar hacia la izquierda','rota hacia la izquierda','rota a la izquierda','rota izquierda'],7:['excava','excavar','baja el brazo','bajar el brazo','cavar'],8:['soltar','soltar la carga','suelta la carga','suelta','sube el brazo','subir el brazo','descargar'],9:['luz','encender la luz','activar la luz','enciende la luz','activa la luz'],10:['sonido','activar el sonido','encender el sonido','activa el sonido','enciende el sonido','toca la bocina']}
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
