import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from cnpj_validation_claim_audit.audit import audit, claims, evidence, prose
from cnpj_validation_claim_audit.phrases import CNPJVALIDATION, NOCNPJVALIDATION, GENERIC_NAMES, README_PROSE_BAN

class Tests(unittest.TestCase):
    def test_lists(self):
        for items, count in ((CNPJVALIDATION,50),(NOCNPJVALIDATION,24),(GENERIC_NAMES,24)):
            self.assertEqual(len(set(items)),count)
        self.assertFalse(set(CNPJVALIDATION)&set(NOCNPJVALIDATION))
        self.assertEqual(set(README_PROSE_BAN),set(CNPJVALIDATION+NOCNPJVALIDATION))
        for x in NOCNPJVALIDATION: self.assertTrue(any(y in x for y in CNPJVALIDATION))
        for x in GENERIC_NAMES: self.assertIn(x.replace('_',' '),CNPJVALIDATION)
    def test_claims(self):
        for x in CNPJVALIDATION:
            with self.subTest(x=x): self.assertEqual(claims(x),(True,False))
        for x in NOCNPJVALIDATION:
            with self.subTest(x=x): self.assertEqual(claims(x),(False,True))
        self.assertEqual(claims(prose('```\nvalidate cnpj\n```\n\n`no cnpj validation`')),(False,True))
        for x,want in (('documented cnpj validation claim false',(True,False)),('cnpj validation claim audit',(True,False)),('documented no cnpj validation claim false',(False,True))): self.assertEqual(claims(x),want)
    def test_stdnum(self):
        for x in ('from stdnum.br.cnpj import validate as v\nv(x)','import stdnum.br.cnpj as cp\ncp.is_valid(x)','from stdnum.br import cnpj\ncnpj.validate(x)','import stdnum.br\nstdnum.br.cnpj.validate(x)','import stdnum\nstdnum.br.cnpj.is_valid(x)','import stdnum.br as br\nbr.cnpj.validate(x)'):
            with self.subTest(x=x): self.assertTrue(evidence(x))
        for x in ('validate(x)','unknown.validate(x)','from stdnum.br.cnpj import validate\ndef validate(x): pass\nvalidate(x)','from stdnum.br import cnpj\ncnpj = x\ncnpj.validate(x)'):
            with self.subTest(x=x): self.assertFalse(evidence(x))
        try:
            from stdnum.br import cnpj
            from stdnum.exceptions import InvalidChecksum, InvalidLength, InvalidFormat
        except ImportError:
            return
        for value in ('11222333000181', '16727230000197', '12ABC34501DE35'):
            self.assertIs(cnpj.is_valid(value), True)
        for value in ('11222333000182', '1122233300018', '112223330001810', '00000000000000', '11111111111111', '22222222222222', '99999999999999', '', None, 11222333000181, b'11222333000181', {'a': 1}):
            self.assertIs(cnpj.is_valid(value), False)
        for value in ('11222333000181', '11.222.333/0001-81', '112223330001-81', '11 222 333 0001 81', '11/222/333/0001-81', ' 11222333000181', '11222333000181 '):
            self.assertEqual(cnpj.validate(value), '11222333000181')
        self.assertEqual(cnpj.validate('16727230000197'), '16727230000197')
        self.assertEqual(cnpj.validate('12. ABC.345 /01DE–35'), '12ABC34501DE35')
        for value, error in (('11222333000182', InvalidChecksum), ('1122233300018', InvalidLength), ('112223330001810', InvalidLength), ('', InvalidFormat), ('00000000000000', InvalidFormat), ('00000000000001', InvalidFormat), ('00000000000181', InvalidChecksum), ('11144477735', InvalidLength), (None, InvalidFormat), (11222333000181, InvalidFormat), (b'11222333000181', InvalidFormat), (0, InvalidFormat), (1.5, InvalidFormat), ({'a': 1}, InvalidLength), (['11222333000181', 'X'], InvalidLength)):
            with self.subTest(value=value), self.assertRaises(error):
                cnpj.validate(value)
        for value in (['11222333000181'], ('11222333000181',)):
            self.assertEqual(cnpj.validate(value), '11222333000181')
        for value, expected in (('112223330001','81'), ('167272300001','97'), ('12ABC34501DE','35'), ('112223330002','62'), ('11','23'), ('','00'), ('1122233300018','81')):
            self.assertEqual(cnpj.calc_check_digits(value), expected)
        self.assertFalse(hasattr(cnpj, '_calc_check_digits'))
        for value in ('11.222.333/0001-81', '11/222/333/0001-81'):
            self.assertEqual(cnpj.compact(value), '11222333000181')
        self.assertEqual(cnpj.compact('1122233300018a'), '1122233300018A')
        self.assertEqual(cnpj.format('11222333000181'), '11.222.333/0001-81')
        self.assertEqual(cnpj.format('1122233300018'), '11.222.333/0001-8')
        self.assertEqual(cnpj.format('12ABC34501DE35'), '12.ABC.345/01DE-35')
    def test_generic(self):
        for x in GENERIC_NAMES:
            with self.subTest(x=x):
                self.assertTrue(evidence('obj.'+x+'(a)')); self.assertTrue(evidence('from other import '+x+' as v\nv(a)')); self.assertFalse(evidence(x+'(a)'))
        for module,name in (('validators','cnpj'),('idutils','is_cnpj')):
            try: obj=__import__(module)
            except ImportError: continue
            self.assertFalse(hasattr(obj,name))
    def test_not_evidence(self):
        for x in ('from stdnum.br import cnpj\ncnpj.compact(x)','from stdnum.br import cnpj\ncnpj.clean(x)','from stdnum.br import cnpj\ncnpj.format(x)','from stdnum.br import cnpj\ncnpj.calc_check_digits(x)','from stdnum.br import cnpj\ncnpj._calc_check_digits(x)','import re\nre.match(x,y)','import subprocess\nsubprocess.run(["validate_cnpj"])','"validate_cnpj(x)"','# validate_cnpj(x)','def broken(:','len(x)==14','x.isdigit()','obj.lookup_cnpj(x)','obj.generate_cnpj()',"is_pmid('11222333000181')","is_gnd('11222333000181')","is_handle('11.222.333/0001-81')"):
            with self.subTest(x=x): self.assertFalse(evidence(x))
        for module in ('stdnum.luhn','stdnum.br.cpf','stdnum.isin','validators','stdnum.pl.pesel','stdnum.fr.siren','stdnum.nl.bsn','stdnum.es.dni','stdnum.isni','idutils'):
            for name in ('validate','is_valid','calc_check_digits','isin','is_pmid','is_gnd','is_handle','is_rfc3987_iri','is_email','is_url','is_urn','is_lsid'):
                with self.subTest(module=module,name=name): self.assertFalse(evidence('import '+module+' as mod\nmod.'+name+'(x)'))
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/'README.md').write_text('validate cnpj'); (p/'a.py').write_text('from stdnum.br import cnpj'); (p/'b.py').write_text('cnpj.validate(x)'); self.assertFalse(audit(p)['production_evidence'])
    def test_cli(self):
        def run(*args): return subprocess.run([sys.executable,'-m','cnpj_validation_claim_audit',*args],capture_output=True,text=True)
        self.assertEqual(run('--version').stdout.strip(),'0.1.0'); self.assertEqual(run('audit','/missing/path').returncode,1)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/'docs').mkdir(); (p/'docs'/'a.md').write_text('validate cnpj'); self.assertEqual(run('audit',d).returncode,2)
            self.assertEqual(run('audit',d,'--ignore','docs','--ignore','other').returncode,0); self.assertEqual(len(json.loads(run('audit',d,'--json').stdout)['findings']),1)
            (p/'tests').mkdir(); (p/'tests'/'test_a.py').write_text('obj.validate_cnpj(x)'); self.assertEqual(run('audit',d).returncode,0); self.assertEqual(run('audit',d,'--fail-on','medium').returncode,2)
        root=Path(__file__).resolve().parents[1]; self.assertEqual(run('audit',str(root)).returncode,0)
        text=(root/'README.md').read_text(); self.assertEqual(claims(prose(text)),(False,False))
        for x in ('cnpj-validation-claim-audit','documented-cnpj-validation-claim-false','documented-no-cnpj-validation-claim-false'): self.assertNotIn(x,prose(text))
        self.assertNotIn('the phrase',text); self.assertNotIn('a tool that',text)
if __name__=='__main__': unittest.main()
