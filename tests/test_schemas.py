import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
from schemas import PHRASES,from_transcript
class TestCommands(unittest.TestCase):
 def test_catalog(self):
  for code,phrases in PHRASES.items():
   for phrase in phrases:
    with self.subTest(phrase=phrase):
     p=from_transcript(' '+phrase.upper()+'!');self.assertTrue(p.valido);self.assertEqual(p.codigo,code)
 def test_reject(self):
  for phrase in ['no avances','avanza y retrocede','demo','no detener','']:
   self.assertFalse(from_transcript(phrase).valido)
if __name__=='__main__':unittest.main()
