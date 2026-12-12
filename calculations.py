"""Hedi energy harvesting. Run: python calculations.py   (needs pandas, matplotlib; CSVs in the same folder)."""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---- inputs: insole_power_spec.csv and PZ-H40 datasheet ----
CAP_MAH, VOLT, POWER_MW = 120, 3.7, 1.5
E_TYP, E_LOW, E_HIGH = 0.8, 0.5, 1.2      # mJ per step, per insole
A, B, V_MIN = 0.31, 0.49, 0.6             # my fit of the datasheet chart: E = A + B*v, zero below V_MIN
BT_SHARE, SYNC_NOW, SYNC_NEW = 0.6, 10, 30  # ASSUMPTION: Bluetooth share of power (to be measured)

battery_j = CAP_MAH * VOLT * 3.6
use_j_day = POWER_MW / 1000 * 86400
life = battery_j / use_j_day
print(f"Battery {battery_j:.0f} J, use {use_j_day:.1f} J/day, life {life:.2f} days\n")

d = pd.read_csv("hedi_daily_steps.csv", parse_dates=["date"])
w = d[d.steps.notna()].copy()                       # drops the 6 not-worn days
w["e_speed"] = (A + B * w.gait_speed_m_s).where(w.gait_speed_m_s >= V_MIN, 0)

# ---- CHECK: do the steps count both feet? ----
ok = w[w.event != "Short wear day"]
ratio = (ok.steps / ok.walking_min / 60 * ok.avg_step_length_cm / 100 / ok.gait_speed_m_s).mean()
print(f"step rate x step length / gait speed = {ratio:.2f}  -> 1.0 means every counted step is a heel strike of EITHER foot.")
print("One insole feels only its own foot: SHARE = 0.5. (If he wore a pair, each insole still gets 0.5.)\n")
SHARE = 0.5

def harvest(x, e=E_TYP, speed=False, share=SHARE):
    return ((x.steps * x.e_speed).mean() if speed else x.steps.mean() * e) / 1000 * share

def report(name, x, **kw):
    j = harvest(x, **kw)
    nl = battery_j / (use_j_day - j)
    print(f"{name:30s} steps/day {x.steps.mean():6.0f}  harvest {j:5.2f} J = {j/use_j_day:5.2%} of use  "
          f"battery {nl:5.2f} d (+{(nl-life)*24:4.1f} h)")
    return j

fall = pd.Timestamp("2026-10-01")
last30 = w[w.date >= d.date.max() - pd.Timedelta(days=29)]
print("PER INSOLE (main answer)")
report("Before fall (Sep)", w[w.date < fall])
report("After fall (Oct-Nov)", w[w.date >= fall])
j_now = report("Last 30 days (now)", last30)
report("  speed model", last30, speed=True)
report("  low 0.5 mJ", last30, e=E_LOW)
report("  high 1.2 mJ", last30, e=E_HIGH)
report("90-day mean (misleading)", w)
print("\nSIMPLE VERSION (every counted step x 0.8 mJ, no per-foot split)")
report("Last 30 days (now)", last30, share=1.0)

print(f"\nSteps/day to run the insole on harvesting alone: {use_j_day/(E_TYP/1000)/SHARE:,.0f} counted steps (per insole)")
print(f"Average harvested power now: {j_now/86400*1e6:.0f} uW vs {POWER_MW*1000:.0f} uW needed")

print("\nIDEA: sync Bluetooth less often (battery life in days, harvest included)")
print("BT share of power ->  " + "  ".join(f"{s:>4.0%}" for s in (0.3, 0.5, 0.6, 0.8)))
for new in (20, 30, 60):
    row = []
    for s in (0.3, 0.5, 0.6, 0.8):
        mw = POWER_MW * ((1 - s) + s * SYNC_NOW / new)
        row.append(battery_j / (mw / 1000 * 86400 - j_now))
    print(f"sync every {new:>2} min     " + "  ".join(f"{x:5.1f}" for x in row))

# ---- charts ----
fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
ax[0].bar(w.date, w.steps, color="#4a78b5", width=0.9)
ax[0].axvline(fall, color="red", ls="--"); ax[0].text(fall, w.steps.max()*0.95, " fall, 1 Oct", color="red")
ax[0].set_title("Hédi's steps per day"); ax[0].tick_params(axis="x", rotation=30)
gain_h = battery_j/(use_j_day-j_now)-life
mw = POWER_MW*((1-BT_SHARE)+BT_SHARE*SYNC_NOW/SYNC_NEW)
gain_s = battery_j/(mw/1000*86400-j_now)-life
ax[1].bar(["Harvesting\n(per insole)", "Sync every 30 min\n(assumes BT = 60%)"], [gain_h, gain_s], color=["#c0792b", "#2e8b57"])
for i, v in enumerate([gain_h, gain_s]): ax[1].text(i, v, f"+{v:.1f} d", ha="center", va="bottom")
ax[1].set_title("Extra battery life (days)")
plt.tight_layout(); plt.savefig("charts.png", dpi=130)
print("\nSaved charts.png")
