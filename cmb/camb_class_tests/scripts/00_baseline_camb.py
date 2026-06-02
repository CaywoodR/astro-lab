import numpy as np
import matplotlib.pyplot as plt
import camb
from camb import model

# ------------------------------------------------------------
# Baseline Lambda-CDM CMB spectrum test
# ------------------------------------------------------------

# Maximum multipole to compute.
# ell roughly corresponds to angular scale:
# low ell = large angular scale
# high ell = small angular scale
ell_max = 2500

# Create a CAMB parameter object.
pars = camb.CAMBparams()

# Set a standard-ish flat Lambda-CDM cosmology.
# H0: Hubble parameter today in km/s/Mpc
# ombh2: physical baryon density Omega_b h^2
# omch2: physical cold dark matter density Omega_c h^2
# tau: optical depth to reionization
pars.set_cosmology(
    H0=67.5,
    ombh2=0.022,
    omch2=0.122,
    tau=0.06
)

# Set primordial scalar power spectrum.
# As: scalar amplitude
# ns: scalar spectral index
pars.InitPower.set_params(
    As=2.0e-9,
    ns=0.965
)

# Tell CAMB how far in ell to calculate.
pars.set_for_lmax(
    ell_max,
    lens_potential_accuracy=0
)

# Ask CAMB for the results.
results = camb.get_results(pars)

# Get CMB power spectra.
# CMB_unit='muK' puts the spectra into microkelvin units.
powers = results.get_cmb_power_spectra(
    pars,
    CMB_unit="muK"
)

# total contains lensed scalar spectra in columns:
# TT, EE, BB, TE
total = powers["total"]

# Multipole values ell = 0, 1, 2, ...
ells = np.arange(total.shape[0])

# CAMB returns D_ell = ell(ell+1) C_ell / (2 pi)
# for these spectra.
TT = total[:, 0]
EE = total[:, 1]
BB = total[:, 2]
TE = total[:, 3]

# Save numerical output.
np.savetxt(
    "outputs/cls/baseline_lcdm_cls.txt",
    np.column_stack([ells, TT, EE, BB, TE]),
    header="ell TT EE BB TE  units: D_ell in microK^2"
)

# Plot TT spectrum.
plt.figure(figsize=(9, 5))
plt.plot(ells[2:], TT[2:], linewidth=1.5)
plt.xlabel(r"Multipole $\ell$")
plt.ylabel(r"$D_\ell^{TT} = \ell(\ell+1)C_\ell^{TT}/(2\pi)$ [$\mu K^2$]")
plt.title("Baseline Lambda-CDM CMB Temperature Power Spectrum")
plt.xlim(2, ell_max)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("figures/baseline_lcdm_TT.png", dpi=200)
plt.show()

print("CAMB baseline test complete.")
print("Saved numerical spectrum to: outputs/cls/baseline_lcdm_cls.txt")
print("Saved figure to: figures/baseline_lcdm_TT.png")
print("First acoustic peak should appear near ell ~ 200.")
