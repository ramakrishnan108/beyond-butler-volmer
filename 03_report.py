"""Step 3. Write report.md and report.html from the saved steps."""

import numpy as np

from socmodels import report, results


def main():
    atoms = results.load("atoms")[0]
    kin = results.load("kinetics")[0]
    E = {k: np.abs(np.array(v)).max() for k, v in kin["errs"].items()}
    shift = np.abs(np.array(kin["energetics_mV"])).max()

    summary = (
        "**Summary.** An elementary-step model of a Ni–YSZ anode (Cantera) is compared with fitted "
        "Butler–Volmer laws on gas compositions that the fit did not see. With one constant exchange "
        "current the error on unseen steam-rich gas reaches %.0f mV; with an exchange current that "
        "depends on gas composition it is %.0f mV. Marcus–Hush–Chidsey with a 1 eV reorganisation "
        "energy differs from Butler–Volmer by %.1f mV at 0.8 A/cm² and 1073 K. An uncertainty of "
        "±%.2f eV on the adsorption energy of hydrogen moves the anode overpotential by up to %.0f mV."
        % (E["const_i0_setB"], E["fitA_setB"], abs(kin["mhc_minus_bv_mV"]["1.0"][2]), atoms["dE_H_eV"], shift)
    )
    lines = [
        "# Electrode kinetics beyond Butler–Volmer",
        "",
        report.byline("beyond-butler-volmer"),
        "",
        summary,
        "",
    ]
    lines += report.section(
        "1. Atomistic energetics",
        "atoms",
        "fig1_adsorption",
        "Adsorption energies on a Ni(111) slab (3×3×4 atoms). Uncertainty carried forward on adsorbed "
        "hydrogen: %.2f eV (%s). " % (atoms["dE_H_eV"], atoms["dE_H_source"]) + " ".join(atoms["notes"]),
    )
    lines += report.section(
        "2. Electrode kinetics",
        "kinetics",
        "fig2_kinetics",
        "Set A (fitted): H2 fractions 0.97, 0.90, 0.80. Set B (not seen): 0.60, 0.40, 0.20, 0.10. "
        "Check: the equilibrium potential follows the Nernst slope (%.4f V computed, %.4f V expected). "
        "The Marcus–Hush–Chidsey closed formula as coded here deviates from the full integral by up "
        "to %.0f %% over ±0.6 V, so the results use the integral."
        % (kin["nernst_check"][0], kin["nernst_check"][1], 100 * max(kin["mhc_formula_max_rel_err"])),
    )
    lines += [
        "## What is simplified",
        "",
        "- The mechanism file `sofc.yaml` shipped with Cantera has the right structure but example rate "
        "constants. Run `02_kinetics.py --mechanism your_file.yaml` with a published Ni–YSZ mechanism to "
        "get real kinetics.",
        '- The "data" that Butler–Volmer is tested against are the elementary model itself, not experiments.',
        "- No reference table of adsorption energies is included. Fill `data/adsorption_reference.csv` "
        "from a published benchmark.",
        "- Only hydrogen is carried into the kinetics. Oxygen and CO need a potential trained on surface data.",
        "",
    ]
    report.write(lines)


if __name__ == "__main__":
    main()
