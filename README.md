# Energy harvesting for a smart insole

Practice case 06 (eSteps Health × Mitus AI, PFE 2027). All people and data in the case are fictional.

**Question:** how much energy can a heel harvester (PZ-H40) collect from Hédi's walking, and does it change his insole's 12-day battery?

**Answer:** about 2,700 steps a day gives one insole about **1.1 J a day, 0.8% of its 130 J daily use**, about 2.5 hours more battery. Harvesting cannot power the insole alone. Syncing Bluetooth every 30 minutes instead of every 10 could add about 8 days (assumption to be measured).

| File | What it is |
|---|---|
| `one_page_note.md` | Numbers, method, the four answers |
| `calculations.ipynb` | Notebook with the explained calculation and outputs |
| `calculations.py` | Same calculation as a script; also saves `charts.png` |
| `hedi_harvesting_calc.xlsx` | Same calculation as a spreadsheet |
| `spot_the_mistakes.md` | The 5 mistakes and the fix |
| `try_it_for_real.md` | My own steps compared with Hédi |
| `decision_log.md`, `ai_usage.txt` | Decisions and AI use |
| `hedi_daily_steps.csv`, `insole_power_spec.csv` | Input data |

Run: `pip install pandas matplotlib` then `python calculations.py`.
