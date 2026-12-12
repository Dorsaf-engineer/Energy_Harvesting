# Spot the mistakes

The arithmetic is correct (3.4 J × 3,000 ≈ 10 kJ, 1.5 mW × 86,400 s ≈ 130 J, 10,200 / 130 ≈ 79). The mistakes are in the physics, the inputs and the conclusion.

1. **Wrong energy model.** mgh with a 1 cm heel drop (6.9 J) is the energy released at the heel, not what a thin piezo layer can capture. Most is lost in the foam, the shoe and the ground. *Fix:* use the datasheet, **0.8 mJ per step**, about 4 orders of magnitude lower.
2. **50% conversion is invented.** Piezo harvesters are nowhere near that, and the datasheet value is already the usable energy. *Fix:* apply no extra efficiency.
3. **Ignores walking speed.** Energy per step is 0.5 to 1.2 mJ and depends on speed, and the harvester does nothing below 0.6 m/s. Hédi walks at about 0.8 m/s, below the 1.0 m/s typical point. *Fix:* use his speeds, about 0.6 to 0.7 mJ per step.
4. **Counts every step for one insole.** Hédi's step counts include both feet (step length × step rate = his walking speed), but one insole only feels its own foot. About 1,350 steps harvest, not 2,700 to 3,000. Also, 3,000 is the 90-day average, and he has taken about 2,700 over the last 30 days. *Fix:* use the last 30 days and half the counted steps per insole.
5. **The conclusion is wrong.** The corrected harvest is about 1.1 J a day against 130 J, so harvesting covers about 0.8% (not 79 times). The battery is still needed, because harvesting is also intermittent and the insole runs all day. It adds about 2.5 hours.

**Corrected answer:** At about 2,700 counted steps a day, one insole harvests about 1,350 × 0.8 mJ ≈ 1.1 J a day (about 1.1 J ÷ 130 J ≈ 0.8% of use). The battery stays essential and lasts only about 2.5 hours longer.
