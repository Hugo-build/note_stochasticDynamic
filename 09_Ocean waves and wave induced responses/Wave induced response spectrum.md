

# **1. Using RAOs in spectral analysis for linear cases**

For a linear hydrodynamic system the first-order wave load is

$$\mathbf{f}^{(1)}_{\mathrm{wave}}(i\omega)=\mathbf{G}(\omega)\thinspace\zeta(i\omega),$$

and the motion is

$$\boldsymbol{\eta}(i\omega)=\mathbf{H}(i\omega)\thinspace\zeta(i\omega),$$

with

$$
\mathbf{H}(i\omega)
=\Bigl[-\omega^2\bigl(\mathbf M_{rb}+\mathbf{A}(\omega)\bigr)+i\omega\mathbf{B}(\omega)+\mathbf{C}\Bigr]^{-1}
\mathbf{G}(\omega).
$$

Component-wise,

$$
\eta_j(i\omega)=H_j(i\omega)\thinspace\zeta(i\omega),
\qquad
{}|\eta_j(i\omega)|=|H_j(i\omega)|\thinspace|\zeta(i\omega)|.
$$

In the upcoming lectures of [[Modeling of Ocean Waves]], a harmonic wave component associated with a frequency interval $\mathrm{d}\omega$ of a one-sided spectrum satisfies

$$
\frac{1}{2}\zeta_a^2(\omega)=S_{\zeta\zeta}(\omega)\thinspace\mathrm{d}\omega
\qquad\Rightarrow\qquad
\zeta_a(\omega)=\sqrt{2S_{\zeta\zeta}(\omega)\thinspace\mathrm{d}\omega}.
$$

The same relation holds for each motion component,

$$
\eta_{a,j}(\omega)=\sqrt{2S_{\eta_j\eta_j}(\omega)\thinspace\mathrm{d}\omega}.
$$

Combining $\eta_{a,j}=|H_j|\thinspace\zeta_a$ and cancelling $\mathrm{d}\omega$ gives the **response spectrum** of DoF $j$:

$$
S_{\eta_j\eta_j}(\omega)=\bigl|H_j(i\omega)\bigr|^2 S_{\zeta\zeta}(\omega).
$$

In matrix form, with $\mathbf{H}(i\omega)\in\mathbb{C}^{N_d\times 1}$ and $S_{\zeta\zeta}$ a scalar wave spectrum,

$$
\mathbf S_{\boldsymbol{\eta}\boldsymbol{\eta}}(\omega)
=\mathbf{H}(i\omega)\thinspace S_{\zeta\zeta}(\omega)\thinspace\mathbf{H}^{H}(i\omega)
\in\mathbb{C}^{N_d\times N_d},
$$

where $\mathbf{H}^{H}=\overline{\mathbf{H}}^{\thinspace T}$ is the conjugate transpose. The diagonal of $\mathbf S_{\boldsymbol{\eta}\boldsymbol{\eta}}$ contains the auto-spectra $S_{\eta_j\eta_j}$; the off-diagonal entries

$$
S_{\eta_j\eta_k}(\omega)=H_j(i\omega)\thinspace H_k^{\ast}(i\omega)\thinspace S_{\zeta\zeta}(\omega)
$$

are the **cross-spectra** between DoFs $j$ and $k$. They are needed if a derived quantity (relative motion, bending moment, mooring tension) is a linear combination of several DoFs.

> [!IMPORTANT]
> **Important**
>
>For a **scalar** (single-DoF) transfer function one writes
>
>$$S_{\eta\eta}(\omega)=|H(i\omega)|^2 S_{\zeta\zeta}(\omega).$$
>
>For a **vector** of DoFs the same rule applies *component-wise* to each RAO, or in one stroke as the outer product $\mathbf{H}S_{\zeta\zeta}\mathbf{H}^{H}$. Do not replace $\mathbf{H}$ by a matrix 2-norm and collapse six motions into one spectrum.

Once $S_{\eta_j\eta_j}(\omega)$ is known, the short-term statistics of [[Short-term Statistics]] follow as for any stationary Gaussian process. In particular, for a zero-mean motion,

$$
\sigma_{\eta_j}^2=\int_{0}^{\infty}S_{\eta_j\eta_j}(\omega)\thinspace\mathrm{d}\omega
=\int_{0}^{\infty}\bigl|H_j(i\omega)\bigr|^2 S_{\zeta\zeta}(\omega)\thinspace\mathrm{d}\omega,
$$

and the significant single amplitude is $2\sigma_{\eta_j}$ (or the significant double amplitude $4\sigma_{\eta_j}$, in the same convention as $H_s=4\sigma_{\zeta}$).

<span style="color:rgb(112, 48, 160)">Work flow (linear seakeeping)</span>

1. Compute $\mathbf{A}(\omega)$, $\mathbf{B}(\omega)$, $\mathbf{G}(\omega;\beta)$ and $\mathbf{C}$ from a potential-flow solver (plus rigid-body inertia $\mathbf M_{rb}$).
2. Form $\mathbf{H}(i\omega;\beta)$ and the RAOs $|H_j|$.
3. Choose a wave spectrum $S_{\zeta\zeta}(\omega)$ (and heading $\beta$, or integrate a directional spectrum).
4. Obtain $S_{\eta_j\eta_j}(\omega)=|H_j|^2 S_{\zeta\zeta}$ and the spectral moments.
5. Report $\sigma$, significant motion, and (if needed) short-term extremes.

This chain is valid only while the system remains linear. Large motions, viscous drag, slamming, and second-order drift require the nonlinear time-domain extension discussed in [[Introduction to Static and Dynamic Analysis]].



|                   | Dual / $n$-DoF oscillator                                                   | Linear floating bodies                                                                                 |
| ----------------- | --------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| Unknown           | $\mathbf{x}(t)\in\mathbb{R}^{n}$                                            | $\boldsymbol{\eta}(t)\in\mathbb{R}^{N_d}$, usually $N_d=6$ ($N_b \times N_d$ for $N_b$ floating units) |
| Mass              | $\mathbf{M}$ (structural)                                                   | $\mathbf M_{rb}+\mathbf{A}(\omega)$                                                                   |
| Damping           | $\mathbf{C}$ ( Constant, due to friction or pseudo damping)                 | $\mathbf{B}(\omega)$ (radiation; plus extra linear viscous if needed)                                  |
| Restoring         | $\mathbf{K}$ (springs)                                                      | $\mathbf{C}$ (hydrostatics $\pm$ linearized mooring)                                                   |
| Load              | $\mathbf{f}(t)$ prescribed                                                  | $\mathbf f_{\mathrm{exc}}=\mathbf{G}(\omega)\zeta$                                                    |
| Transfer function | $\mathbf{H}=\mathbf{Z}^{-1}$ maps force $\to$ motion                        | $\mathbf{H}=\mathbf H_f\mathbf{G}$ maps wave $\to$ motion (RAO)                                       |
| Spectrum          | $S_{\mathbf{x}\mathbf{x}}=\mathbf{H}S_{\mathbf{f}\mathbf{f}}\mathbf{H}^{H}$ | $S_{\boldsymbol{\eta}\boldsymbol{\eta}}=\mathbf{H}S_{\zeta\zeta}\mathbf{H}^{H}$                        |





---
# 2. Simulating nonlinear systems