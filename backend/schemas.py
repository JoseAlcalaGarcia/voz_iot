from pydantic import BaseModel, ConfigDict, Field, model_validator
import unicodedata, re
PHRASES={1:['avanza','avanza hacia adelante','adelante'],2:['retrocede','da marcha atrás','reversa'],3:['gira a la derecha','giro derecha'],4:['gira a la izquierda','giro izquierda'],5:['rota hacia la derecha','rota a la derecha'],6:['rota hacia la izquierda','rota a la izquierda'],7:['excava','excavar'],8:['suelta la carga','suelta'],9:['enciende la luz','activa la luz'],10:['activa el sonido','enciende el sonido']}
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
   if self.codigo not in PHRASES or normalize(self.transcripcion) not in [normalize(p) for p in PHRASES[self.codigo]] or not 250<=self.duracion_ms<=2000: raise ValueError('Orden no permitida')
  elif self.codigo is not None or self.duracion_ms!=0: raise ValueError('Propuesta inválida inconsistente')
  return self
