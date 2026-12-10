"""
MAE 3270 - Torque wrench design: hand-calculation script
Cantilever model: clamped at the drive, lateral load P = M/L at distance L.
Bending is about the z axis (load along y), so h is the dimension IN the load
direction and b is the thickness perpendicular to it (matches Figure 2).

HOW TO USE
- Do NOT edit the Material class. It is a blank template.
- To add a material, create one at the bottom (in the __main__ block), e.g.
      ti64 = Material("Ti-6Al-4V", E=16e6, su=114e3, ...)
- Write powers of ten as 16e6, not 16*(10^6)  (in Python ^ is NOT a power).
- Then call size(material, L) to get h and b, and evaluate(...) to check them.
"""
from dataclasses import dataclass
from math import pi, sqrt, log10, floor, ceil

M = 600.0          # rated torque, in-lbf
A_CRACK = 0.04     # assumed crack depth, in
Y_EDGE = 1.12      # edge-crack geometry factor (reproduces the baseline 1.06)
X_O, X_K, X_S = 2.0, 2.0, 1.5   # required safety factors
DELTA_REQ = 1.0    # required load-point deflection, in


# ---------------- template: leave this alone ----------------
@dataclass
class Material:
    name: str
    E: float          # Young's modulus, psi
    su: float         # yield (ductile) or ultimate (brittle), psi
    KIC: float        # fracture toughness, psi*sqrt(in)
    sfatigue: float   # fatigue strength at 1e5 cycles, R = -1, psi
    rho: float        # density, lb/in^3
    cost: float       # price, $/lb
    recyclable: str = "?"
    fresh_water: str = "?"
    machinability: str = "?"


def fatigue_at(N, s_ult, s_1e7):
    """Estimate fully reversed fatigue strength at N cycles from Granta's 1e7 value (Basquin line
    anchored at the tensile strength at one reversal)."""
    b = log10(s_1e7 / s_ult) / log10(2e7)
    return s_ult * (2 * N) ** b


def evaluate(mat: Material, L: float, h: float, b: float, verbose=True):
    P = M / L
    I = b * h**3 / 12.0                     # about z (load along y)
    delta = P * L**3 / (3 * mat.E * I)      # load-point deflection
    sigma = M * (h / 2) / I                 # max bending stress at the drive
    sf_strength = mat.su / sigma
    sf_crack = mat.KIC / (Y_EDGE * sigma * sqrt(pi * A_CRACK))
    sf_fatigue = mat.sfatigue / sigma
    weight = mat.rho * b * h * L
    cost = weight * mat.cost

    ok = (delta >= DELTA_REQ and sf_strength >= X_O
          and sf_crack >= X_K and sf_fatigue >= X_S)
    if verbose:
        flag = lambda c: "" if c else "  <-- FAILS"
        print(f"\n=== {mat.name}: L={L:.3f}, h={h:.4f}, b={b:.4f} in ===")
        print(f"load point deflection = {delta:.3f} in{flag(delta >= DELTA_REQ)}")
        print(f"max normal stress     = {sigma/1e3:.2f} ksi")
        print(f"SF strength           = {sf_strength:.2f}{flag(sf_strength >= X_O)}")
        print(f"SF crack growth       = {sf_crack:.2f}{flag(sf_crack >= X_K)}")
        print(f"SF fatigue            = {sf_fatigue:.2f}{flag(sf_fatigue >= X_S)}")
        print(f"weight = {weight:.3f} lb, material cost = ${cost:.2f}")
        print(f"recyclable: {mat.recyclable}, fresh water: {mat.fresh_water}, "
              f"machinability: {mat.machinability}")
        print("MEETS ALL REQUIREMENTS" if ok else "does NOT meet requirements")
    return dict(delta=delta, sigma=sigma, sf_strength=sf_strength,
                sf_crack=sf_crack, sf_fatigue=sf_fatigue,
                weight=weight, cost=cost, ok=ok)


def allowable_stress(mat: Material):
    """Largest stress allowed by each failure mode; the smallest one governs."""
    limits = {
        "strength": mat.su / X_O,
        "crack":    mat.KIC / (X_K * Y_EDGE * sqrt(pi * A_CRACK)),
        "fatigue":  mat.sfatigue / X_S,
    }
    gov = min(limits, key=limits.get)
    return limits[gov], gov, limits


def size(mat: Material, L: float, margin=0.95):
    """
    Key result: delta = (2/3) * (sigma/E) * L^2 / h
    So at the allowable stress, the largest h that still gives 1 in is
        h_max = (2/3) * (sigma_allow/E) * L^2 / DELTA_REQ
    Use h slightly below h_max (margin), then pick b so sigma = sigma_allow:
        b = 6M / (sigma_allow * h^2)
    """
    s_allow, gov, limits = allowable_stress(mat)
    h_max = (2 / 3) * (s_allow / mat.E) * L**2 / DELTA_REQ
    h = margin * h_max
    b = 6 * M / (s_allow * h**2)
    print(f"\n--- sizing {mat.name} at L = {L} in ---")
    for k, v in limits.items():
        print(f"  stress limit from {k:8s}: {v/1e3:6.1f} ksi")
    print(f"  governing: {gov}, sigma_allow = {s_allow/1e3:.1f} ksi, "
          f"strain index sigma/E = {s_allow/mat.E:.2e}")
    print(f"  h_max = {h_max:.3f} in -> using h = {h:.3f}, b = {b:.3f} in")
    return h, b


# ---------------- your materials go here ----------------
if __name__ == "__main__":
    # 1) Baseline check (should reproduce 0.421 in, 35.56 ksi, 10.4, 1.06, 4.22)
    m42 = Material("M42 Steel", E=32e6, su=370e3, KIC=15e3, sfatigue=150e3,
                   rho=0.29, cost=6, recyclable="yes",
                   fresh_water="acceptable", machinability="average")
    evaluate(m42, L=16, h=0.45, b=0.5)

    # 2) Ti-6Al-4V, Granta values
    TI_FAT_1E7 = 47.4e3   # Granta fatigue strength at 1e7 cycles, psi
    TI_UTS = 125000         # <-- put Granta TENSILE strength here (psi) to convert 1e7 -> 1e5
    ti_fat = fatigue_at(1e5, TI_UTS, TI_FAT_1E7) if TI_UTS else TI_FAT_1E7

    ti64 = Material("Ti-6Al-4V", E=16e6, su=114e3, KIC=76.4e3, sfatigue=ti_fat,
                    rho=0.159, cost=12.4, recyclable="yes",
                    fresh_water="Excellent", machinability="Poor (38.2 SFM)")

    for L in (16, 18):
        h, b = size(ti64, L)
        # round h down (keeps deflection), then recompute b for that h and round it up (keeps stress)
        h_r = floor(h * 200) / 200
        s_allow, _, _ = allowable_stress(ti64)
        b_r = ceil(6 * M / (s_allow * h_r**2) * 200) / 200
        evaluate(ti64, L, h_r, b_r)
    SS_FAT_1E7 = 52.8e3   # Granta fatigue strength at 1e7 cycles, psi
    SS_UTS = 155000         # <-- put Granta TENSILE strength here (psi) to convert 1e7 -> 1e5
    SS_fat = fatigue_at(1e5, SS_UTS, SS_FAT_1E7) if SS_UTS else SS_FAT_1E7
    SS = Material("17-4PH", E=28.6e6, su=145e3, KIC=106e3, sfatigue=SS_fat,
                    rho=0.282, cost=3.36, recyclable="yes",
                    fresh_water="Excellent", machinability="Poor (44 SFM)")

    for L in (16, 18):
        h, b = size(SS, L)
        # round h down (keeps deflection), then recompute b for that h and round it up (keeps stress)
        h_r = floor(h * 200) / 200
        s_allow, _, _ = allowable_stress(SS)
        b_r = ceil(6 * M / (s_allow * h_r**2) * 200) / 200
        evaluate(SS, L, h_r, b_r)

    # 3) Next material: copy the block above, e.g.
    # al7075 = Material("Al 7075-T6", E=..., su=..., KIC=..., sfatigue=...,
    #                   rho=..., cost=..., recyclable="yes",
    #                   fresh_water="...", machinability="...")
