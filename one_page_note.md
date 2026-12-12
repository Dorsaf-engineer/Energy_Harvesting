# Energy harvesting for Hédi's smart insole: one-page note

Calculation: `calculations.py` and `hedi_harvesting_calc.xlsx` (same numbers; the spreadsheet recalculates from its Inputs sheet).

## Answer in one paragraph
Hédi now takes about 2,700 steps a day. One insole feels only its own foot, so it harvests about **1.1 J a day**, which is **0.8% of the 130 J the insole uses**. Battery life goes from 12.3 to 12.4 days, about **2.5 hours more**. Harvesting cannot power the insole alone. Even at the best datasheet value and with his steps back at pre-fall levels, it stays under 3%. Syncing Bluetooth less often saves far more (about 8 days, see 4).

![Steps per day and battery gain](charts.png)

## Method
- Energy per day = steps per day × energy per step. Steps come from `hedi_daily_steps.csv`. I dropped the 6 not-worn days and kept the 2 short-wear days (their steps are real). Energy per step comes from the PZ-H40 datasheet: 0.8 mJ typical, 0.5 to 1.2 mJ range, nothing below 0.6 m/s. I fitted a straight line to the datasheet chart (E ≈ 0.31 + 0.49 × speed) for a speed-dependent version.
- Battery: 120 mAh × 3.7 V = 1,598 J. The insole uses 1.5 mW = 129.6 J a day, so 12.3 days, which matches the story.
- **Steps count both feet.** I checked this: step rate × step length ÷ gait speed is 1.00 on average. So a counted step is a heel strike of either foot, and one insole harvests about half of them. This is the choice that matters most. The simple version (every counted step × 0.8 mJ) gives 2.2 J and 1.7%, and it is shown in the files too.
- **The fall splits the data.** Steps were about 4,700 a day in September, about 1,100 right after the fall on 1 October, and about 2,700 over the last 30 days (recovering about 40 steps a day each day). The 90-day mean hides this, so I use the last 30 days.

## 1. Daily harvest (per insole)
| Period | Steps/day | Harvest | Share of daily use |
|---|---|---|---|
| Before the fall | 4,657 | 1.9 J | 1.4% |
| After the fall | 2,181 | 0.9 J | 0.7% |
| **Last 30 days (now)** | **2,711** | **1.1 J** (0.7 to 1.6 J across the lab range; 0.95 J with the speed model) | **0.8%** |

## 2. Battery and "harvesting alone?"
- Battery life 12.3 → 12.4 days (+2.5 h; at the best lab value +3.8 h).
- **No.** He would need about 324,000 counted steps a day, he takes about 2,700. Average harvested power is about 13 µW against 1,500 µW needed.
- The supercapacitor stores 2.6 J, about 28 minutes of insole power. It smooths the steps, it does not replace the battery.

## 3. Who gains most and least
- **Most:** heavier people who walk fast and take many steps (energy per step rises with speed and weight). A healthy adult with 10,000 steps at 1.2 m/s would harvest about 4.5 J per insole, around 3.5% of use.
- **Least:** Hédi, especially right after the fall: about 1,100 steps at 0.69 m/s gives about 0.35 J, or 0.3% of use. Few, slow steps are the worst case for a heel harvester.
- The datasheet covers walking at 0.5 to 1.4 m/s on a treadmill (12 adults), not stairs, uneven ground or running.

## 4. A better way to save battery: sync less often
The spec says the load is "sensors and a Bluetooth sync every 10 minutes". If Bluetooth is 60% of the 1.5 mW, syncing every 30 minutes (batching data) gives **about 21 days, +8.5 days**, which is about 80 times the harvesting gain, with no extra hardware. The Bluetooth share is my assumption, so I tested it:

| Sync every | BT = 30% | BT = 50% | BT = 60% | BT = 80% |
|---|---|---|---|---|
| 20 min | 14.7 d | 16.6 d | 17.8 d | 20.8 d |
| 30 min | 15.6 d | 18.7 d | 20.8 d | 26.9 d |
| 60 min | 16.6 d | 21.5 d | 25.1 d | 38.0 d |

Even at a low Bluetooth share it beats harvesting by far. Harvesting is better kept for a tiny always-on circuit, such as a wake-on-motion sensor (13 µW is plenty for that).

## What I am unsure about
- Whether he wears one insole or a pair does not change the per-insole result. If both insoles harvest, the total doubles but so does the load.
- Bluetooth share of power (60%) is an assumption and must be measured on a real insole.
- The datasheet is preliminary and small, and regulator losses are not given.
