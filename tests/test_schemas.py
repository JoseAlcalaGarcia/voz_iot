import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
import pytest
from schemas import Proposal,PHRASES
@pytest.mark.parametrize('code',list(PHRASES))
def test_catalog(code):
 assert Proposal(valido=True,transcripcion=PHRASES[code][0],codigo=code,duracion_ms=1000).codigo==code
@pytest.mark.parametrize('phrase,code',[('no avanza',1),('avanza y retrocede',1),('',1),('avanza',99),('avanza','1')])
def test_reject(phrase,code):
 with pytest.raises(ValueError):Proposal(valido=True,transcripcion=phrase,codigo=code,duracion_ms=1000)
