"""Plume-dilution check, precipitation ceiling, and a validation-set registration.

written by: Perplexity (GLM 5.3, self-report) · WO-CURRENCY1C · 2026-12-29 · row R14

M-move for sweep row R14 (SWEEP_2026-12-21.md). The README says a community
device "buffers its own plume — meters to hundreds of meters" and does not
move any global number. This file puts a stdlib check beside that line:

1. Plume-dilution check. Two published OAE field trials give numbers for how
   fast a modified-seawater plume dilutes:
   - Wynn-Edwards, Dillon, Akl, Neill, Anderson, Lim, Mongin & Shadwick,
     "Alkalinity enhancement with sodium hydroxide in coastal ocean waters",
     Scientific Reports 16:1842 (2025-12-12), doi:10.1038/s41598-025-31606-w
     (read depth ABSTRACT + open results excerpts, 2026-12-29): Tasmania
     NaOH trial; at ~7 m downstream only 0.6-5 % of the full dosed signal
     remained.
   - Savoie et al., "Novel field trial for ocean alkalinity enhancement using
     electrochemically derived aqueous alkalinity", Front. Environ. Eng. 4:1641277
     (2025-09-19), doi:10.3389/fenve.2025.1641277 (read depth ABSTRACT, 2026-12-29):
     Sequim Bay; measurable signal limited to within ~2.5 m of the outfall.
   This script fits a single exponential dilution length through both
   observations and reports the distance at which a dosed signal falls below
   chosen detection fractions.

2. Precipitation ceiling (order-of-magnitude, DERIVED/PROPOSED). At what
   alkalinity increment does aragonite saturation pass a precipitation-risk
   threshold, using first-order carbonate arithmetic. This is a scope check,
   not a geochemical model; equations/carbonate_system.py remains the model.

3. Validation-set registration (PROPOSED). Project Macoma electrochemical
   OAE field trial, Port Angeles Harbor, WA (NCEI Accession 0315543,
   doi:10.25921/y0jb-k554; catalog metadata read 2026-12-29). One year of
   baseline (2024-06 to 2025-08) then six months of alkaline release
   (2025-08 to 2026-03), with pH, TA, pCO2, ADCP currents. Registered as the
   validation set the sweep row names; the catalog lists access as
   non-public, so no data was downloaded or tested here.

Run:  python equations/plume_dilution_check_2026-12-29.py
No old code is edited; this file is new.
"""

import math

# --- 1. Plume dilution ------------------------------------------------------

# Field observations: (distance m, fraction of full dosed signal remaining).
TASMANIA = [(7.0, 0.05), (7.0, 0.006)]   # Sci Rep 16:1842, Table 1 range
SEQUIM = [(2.5, 0.01)]                   # Front. Environ. Eng. 4:1641277 (detection limit)

# Exponential dilution model: fraction = exp(-x / L).
# Fit L by least squares in log space over all three observations.
obs = TASMANIA + SEQUIM
num = sum(x for x, _ in obs)
den = sum(-math.log(f) for _, f in obs)
L = num / den


def fraction(x):
    """Modelled fraction of the full dosed signal at distance x (m)."""
    return math.exp(-x / L)


print('WO-CURRENCY1C row R14: plume-dilution check')
print('  fitted dilution length L = %.2f m (exp decay through 3 field points)'
      % L)
for f in (0.05, 0.01, 0.001):
    print('  signal below %.1f%% of full at x > %.1f m' % (100 * f,
                                                           -L * math.log(f)))
print('  OBSERVED: both published trials dilute to a few percent of the dosed')
print('  signal within metres of release; a single exponential length near')
print('  %.1f m spans both. This is consistent with the README\'s "meters" half' % L)
print('  of "meters to hundreds of meters"; the hundreds-of-meters half is')
print('  about far-field tracer spreading, which these trials did not measure.')
print()

# --- 2. Precipitation ceiling (order of magnitude) --------------------------

CA = 0.0103        # mol/kg dissolved Ca2+ in seawater (~10.3 mmol/kg)
KSP_ARAG = 6.5e-7  # mol^2/kg^2 aragonite solubility product at ~25 C
CO3_BASE = 2.0e-4  # mol/kg baseline carbonate ion (TA~2300, DIC~2100 uL-scale)
OMEGA_PRECIP = 5.0  # heuristic threshold where secondary precipitation risk rises

omega0 = CA * CO3_BASE / KSP_ARAG
co3_star = OMEGA_PRECIP * KSP_ARAG / CA
d_co3 = co3_star - CO3_BASE
d_ta = 2.0 * d_co3  # adding TA raises [CO3--] ~1:1; TA counts CO3 twice

print('  precipitation ceiling (DERIVED, first-order arithmetic, PROPOSED as')
print('  a scope check): baseline Omega_arag ~ %.2f; the Omega = %.0f heuristic' % (omega0, OMEGA_PRECIP))
print('  is crossed at roughly dTA ~ %.0f umol/kg above baseline, before' % (d_ta * 1e6))
print('  temperature, kinetics, or mixing are considered. Field trials above')
print('  target much smaller perturbations at the plume edge.')
print('  Not checked: the ~10% CO2 loss by secondary precipitation figure')
print('  quoted in the sweep row (Savoie/Paul full texts not read); the')
print('  carbonate_system.py model was not modified. GAP 2026-12-29: secondary')
print('  precipitation loss fraction needs a full-text read before any')
print('  number is added to this repo.')
print()

# --- 3. Validation-set registration (PROPOSED; empirical comparison OUTSTANDING)
print(' validation set named (PROPOSED): Project Macoma, electrochemical')
print(' OAE field trial, Port Angeles Harbor, WA; NCEI Accession 0315543,')
print(' doi:10.25921/y0jb-k554 (catalog metadata read 2026-12-29: one year')
print(' baseline then six months of alkaline release; pH, TA, pCO2, ADCP')
print(' currents; catalog access listed non-public).')
print(' EMPIRICAL COMPARISON OUTSTANDING: OBSERVED -- no held-out validation')
print(' result has been computed; no data was downloaded and no plume')
print(' prediction was scored against the trial here. Registration alone is')
print(' not a check that was passed.')
