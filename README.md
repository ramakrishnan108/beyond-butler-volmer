# Electrode kinetics beyond Butler–Volmer

Thrust 2 of the research plan. Working code, not a paper.

**Summary.** An elementary-step model of a Ni–YSZ anode (Cantera) is compared with fitted Butler–Volmer laws on gas compositions that the fit did not see. With one constant exchange current the error on unseen steam-rich gas reaches 180 mV; with an exchange current that depends on gas composition it is 3 mV. Marcus–Hush–Chidsey with a 1 eV reorganisation energy differs from Butler–Volmer by 3.1 mV at 0.8 A/cm² and 1073 K. An uncertainty of ±0.20 eV on the adsorption energy of hydrogen moves the anode overpotential by up to 68 mV.

📄 **Report:** [`report.md`](report.md) · [`report.pdf`](report.pdf) · `report.html` (figures inside the file)

![main figure](results/kinetics/fig2_kinetics.png)

| Butler–Volmer model                   | tested on        | largest error in anode overpotential [mV] |
|---------------------------------------|------------------|-------------------------------------------|
| one constant i0                       | set A (fitted)   | 90                                        |
| one constant i0                       | set B (not seen) | 180                                       |
| i0 with gas dependence, fitted on A   | set A (fitted)   | 1                                         |
| i0 with gas dependence, fitted on A   | set B (not seen) | 3                                         |
| i0 with gas dependence, fitted on all | set B            | 1                                         |

## Quick start

```bash
pip install -r requirements.txt
python run_all.py            # every step in order, then the report
```

Each step is a plain script and can also be run on its own, in order:

| Script | What it does | Time on a laptop CPU |
|---|---|---|
| `01_atoms.py` | adsorption on Ni(111): EMT and MACE-MP-0 (`--no-mace` for EMT only) | 2-3 min |
| `02_kinetics.py` | elementary kinetics (Cantera), Butler–Volmer out of sample, Marcus–Hush–Chidsey, atomistic uncertainty | about 1 min |
| `03_report.py` | report.md and report.html | seconds |

`python run_all.py --from N` starts at step N and keeps the earlier results; `--only N` runs one step.
Results are written to `results/<step>/` (`results.json`, `arrays.npz`, figures, `table.md`).

## Repository

```
NN_*.py          the steps, run in order
run_all.py       runs the steps
socmodels/       model code used by the steps (constants, atoms, elementary, kinetics, results, report)
results/         numbers, arrays, figures and tables of each step
report.md/.pdf   short report built from the results
data/            optional input files (see report.md, last section)
```

The `socmodels` folder is shared with the other repositories of this plan; each repository carries the modules it needs.

## Limits

See "What is simplified" at the end of `report.md`. In short: the kinetic mechanism is Cantera's example file, the 3-D structure is synthetic, and no experimental data are used. The numbers show that the methods run and what they can rank. They are not statements about a real cell. The predictive-control results can differ by a few seconds or millivolts between computers, because the optimiser amplifies round-off.

## Next steps

- Replace the Cantera example mechanism with a published Ni–YSZ mechanism (`02_kinetics.py --mechanism`).
- Test against digitised experimental data.
- Use a potential trained on surface data for oxygen and CO.

## Related repositories

- [soc-chain](https://github.com/ramakrishnan108/soc-chain)
- [porous-electrode-transport](https://github.com/ramakrishnan108/porous-electrode-transport)
- [stack-soft-sensor](https://github.com/ramakrishnan108/stack-soft-sensor)
- [sofc-rnn-mpc](https://github.com/ramakrishnan108/sofc-rnn-mpc)

## Author

P Ramakrishnan — PhD (Chemical Engineering), NIT Rourkela. The implementation was developed with AI-assisted coding.

MIT License.
