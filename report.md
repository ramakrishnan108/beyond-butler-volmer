# Electrode kinetics beyond Butler–Volmer

P Ramakrishnan · working report, 2026-11-26 · repository `beyond-butler-volmer`

**Summary.** An elementary-step model of a Ni–YSZ anode (Cantera) is compared with fitted Butler–Volmer laws on gas compositions that the fit did not see. With one constant exchange current the error on unseen steam-rich gas reaches 180 mV; with an exchange current that depends on gas composition it is 3 mV. Marcus–Hush–Chidsey with a 1 eV reorganisation energy differs from Butler–Volmer by 3.1 mV at 0.8 A/cm² and 1073 K. An uncertainty of ±0.20 eV on the adsorption energy of hydrogen moves the anode overpotential by up to 68 mV.

## 1. Atomistic energetics

![fig1_adsorption](results/atoms/fig1_adsorption.png)

| species | EMT [eV] | MACE-MP-0 [eV] | reference [eV] |
|---------|----------|----------------|----------------|
| H       | -0.54    | -0.59          | not given      |
| O       | -0.42    | 2.28           | not given      |
| CO      | -0.61    | -0.51          | not given      |

Adsorption energies on a Ni(111) slab (3×3×4 atoms). Uncertainty carried forward on adsorbed hydrogen: 0.20 eV (assumed: typical error of computed adsorption energies (arXiv:1801.10560)). MACE-MP-0 values for O and CO on Ni are not reliable (O comes out unbound). Likely cause: its training data (Materials Project) use GGA+U for nickel-oxygen compounds, so Ni-O energies do not match metallic Ni. The H value is not affected. For O and CO use a potential trained on surface data (for example the OC20 family).

## 2. Electrode kinetics

![fig2_kinetics](results/kinetics/fig2_kinetics.png)

| Butler–Volmer model                   | tested on        | largest error in anode overpotential [mV] |
|---------------------------------------|------------------|-------------------------------------------|
| one constant i0                       | set A (fitted)   | 90                                        |
| one constant i0                       | set B (not seen) | 180                                       |
| i0 with gas dependence, fitted on A   | set A (fitted)   | 1                                         |
| i0 with gas dependence, fitted on A   | set B (not seen) | 3                                         |
| i0 with gas dependence, fitted on all | set B            | 1                                         |

Set A (fitted): H2 fractions 0.97, 0.90, 0.80. Set B (not seen): 0.60, 0.40, 0.20, 0.10. Check: the equilibrium potential follows the Nernst slope (-0.1607 V computed, -0.1607 V expected). The Marcus–Hush–Chidsey closed formula as coded here deviates from the full integral by up to 26 % over ±0.6 V, so the results use the integral.

## What is simplified

- The mechanism file `sofc.yaml` shipped with Cantera has the right structure but example rate constants. Run `02_kinetics.py --mechanism your_file.yaml` with a published Ni–YSZ mechanism to get real kinetics.
- The "data" that Butler–Volmer is tested against are the elementary model itself, not experiments.
- No reference table of adsorption energies is included. Fill `data/adsorption_reference.csv` from a published benchmark.
- Only hydrogen is carried into the kinetics. Oxygen and CO need a potential trained on surface data.
