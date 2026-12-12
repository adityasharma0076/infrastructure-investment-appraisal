import unittest
from brt_model import appraisal, SCENARIOS

class TestAppraisal(unittest.TestCase):
    def test_base(self):
        b=appraisal()
        for key,expected in {'economic_npv':63.884421990547814,'bcr':1.1763463516805321,'financial_npv':-307.05687995872165,'pv_benefits':426.15118499271296,'pv_costs':362.26676300216513,'year1_funding_gap':8.325}.items():
            self.assertAlmostEqual(b[key],expected,places=6)
    def test_scenarios(self):
        for name,expected in zip(SCENARIOS,[-139.75948683632635,63.884421990547764,230.61308651574234]):
            self.assertAlmostEqual(appraisal(*SCENARIOS[name])['economic_npv'],expected,places=6)
    def test_identity(self):
        for v in SCENARIOS.values():
            b=appraisal(*v); self.assertAlmostEqual(b['pv_benefits']-b['pv_costs'],b['economic_npv'])

if __name__=='__main__': unittest.main()
