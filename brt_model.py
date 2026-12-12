"""AI-assisted Python reproduction of the original illustrative BRT workbook.
All monetary outputs are millions of constant 2026 CAD.
"""
import csv
from pathlib import Path

SCENARIOS = {'Downside': (.75,.8,1.25), 'Base': (1,1,1), 'Upside': (1.25,1.1,.9)}

def appraisal(ridership=1, time_saving=1, capital=1):
    capex = 8*22.5*capital
    benefits = costs = fares = 0.0
    for year in range(1,21):
        trips = 6*1.012**(year-1)*ridership
        discount = 1.04**-year
        benefits += (trips*12*time_saving/60*22 + 2*1.01**(year-1))*discount
        costs += (12*1.01**(year-1) + (2 if year%5==0 else 0))*discount
        fares += trips*2.45*.25*discount
    return {'capex':capex,'pv_benefits':benefits,'pv_costs':costs+capex,
            'economic_npv':benefits-costs-capex,'bcr':benefits/(costs+capex),
            'financial_npv':fares-costs-capex,'year1_funding_gap':12-6*ridership*2.45*.25}

if __name__ == '__main__':
    rows = [dict(scenario=name,ridership_factor=v[0],time_factor=v[1],capex_factor=v[2],**appraisal(*v)) for name,v in SCENARIOS.items()]
    with Path(__file__).with_name('scenario_results.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys()); writer.writeheader(); writer.writerows(rows)
