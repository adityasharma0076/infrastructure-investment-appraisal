# Infrastructure Investment Appraisal | Toronto-area BRT

Independent illustrative investment feasibility case by Aditya Sharma (November 2026), with an AI-assisted Python reproduction and portfolio dashboard. Not commissioned by or affiliated with Arup, TTC, Metrolinx or any public agency.

![Investment dashboard](BRT_Investment_Dashboard.png)

## Investment question
Should a hypothetical 8 km bus rapid transit corridor advance to pre-feasibility? The model evaluates a CAD $180 million upfront investment over 20 operating years, using a 4% real discount rate and constant 2026 CAD.

## Methodology
- Forecast 6 million opening-year trips, growing 1.2% annually; value 12 minutes saved per trip at $22/hour.
- Separate social benefits from operator cash flows; exclude fare transfers from economic benefits.
- Include incremental operating costs, five-year renewals and an illustrative external-benefit allowance.
- Stress-test ridership, time savings and capital costs; hold operating costs and external benefits constant across scenarios.

## Results
| Metric | Base case |
|---|---:|
| Economic NPV | $63.88M |
| Benefit-cost ratio | 1.1763x |
| Operator financial NPV | -$307.06M |
| First-year operating funding gap | $8.325M |
| Break-even time saving | 10.07 minutes |

Economic NPV ranges from -$139.76M in the downside to +$230.61M in the upside. The original case recommends pre-feasibility only, not construction approval.

## Files and reproduction
- `BRT_Investment_Model.xlsx`: original seven-sheet Excel model, renamed only.
- `BRT_Advisory_Report.pdf`: original advisory report.
- `brt_model.py`: Python reproduction of base and scenario calculations; standard library only.
- `test_brt_model.py`: regression tests against original workbook cached outputs.
- `scenario_results.csv`: Python-generated scenario outputs.
- `MODEL_VALIDATION.md`: validation scope and limitations.

Run `python brt_model.py` and `python -m unittest -v` in the repository directory.

## Limitations
All corridor assumptions are hypothetical, except the contextual fare proxy cited in the original evidence register. No engineering estimate, route demand study, financing structure, residual value or validated external-benefit forecast is included. The workbook's annual schedule is fixed at 20 years; changing its horizon input alone does not extend it. See the original report and workbook for source references and procurement screening.
