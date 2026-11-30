
> [!NOTE]
> **Learning objective**
>
>(i) Write the second-order matrix equation of a linear multi-DoF system, and assemble $\mathbf{M}$, $\mathbf{C}$ and $\mathbf{K}$ from a mass--spring--damper chain.
>(ii) Find the natural frequencies of an undamped multi-DoF system from the generalized eigenvalue problem.
>(iii) Derive the transfer-function matrix and use it for frequency-domain response.
>(iv) Write the linear hydrodynamic equation of motion of a floating body (typically 6 DoFs), with rigid-body mass, added mass, radiation damping and restoring.
>(v) Obtain RAOs and map a wave spectrum to a motion-response spectrum.


The single-DoF oscillator in [[Modeling single-DoF Linear System]] is the building block. A floating vessel, a multi-body platform, or a chain of connected masses has several coupled degrees of freedom. The same second-order linear structure still holds, but the scalars $m$, $c$ and $k$ become matrices, and the displacement becomes a vector.

A marine vessel oscillating in six rigid-body DoFs is shown below.

![](Figs/ship6dof.png)

The linear assumption is the same as in the single-DoF case: the objective is a linear second-order inhomogeneous system. Such a system has a closed-form frequency-domain solution, which is the basis of RAO analysis and spectral response calculation.


---
# **1. From scalars to matrices**

> [!IMPORTANT]
> **Summary**
>
>A linear mechanical system with $n$ degrees of freedom is described by
>
>$$\mathbf{M}\ddot{\mathbf{x}}(t)+\mathbf{C}\dot{\mathbf{x}}(t)+\mathbf{K}\mathbf{x}(t)=\mathbf{f}(t).$$
>
>Superposition still holds: a scaled input produces a likewise scaled output, and the response to a sum of inputs is the sum of the individual responses.

As already introduced in [[Introduction to Static and Dynamic Analysis]], the dynamic behaviour of a linear mechanical system is commonly written as

$$\mathbf M_{g}\ddot{\mathbf{x}}(t)+\mathbf C_{g}\dot{\mathbf{x}}(t)+\mathbf K_{g}\mathbf{x}(t)=\mathbf f_{\mathrm{ext}}(\mathbf{q}(t))=\mathbf f_{\mathrm{ext}}(\mathbf{q},t)$$

where
- $\mathbf{x}(t)\in\mathbb{R}^{n\times 1}$ is the vector of generalized displacements,
- $\dot{\mathbf{x}}(t)$ and $\ddot{\mathbf{x}}(t)$ are the corresponding velocity and acceleration vectors,
- $\mathbf M_{g}\in\mathbb{R}^{n\times n}$ is the generalized mass matrix,
- $\mathbf C_{g}\in\mathbb{R}^{n\times n}$ is the generalized damping matrix,
- $\mathbf K_{g}\in\mathbb{R}^{n\times n}$ is the generalized stiffness matrix,
- $\mathbf f_{\mathrm{ext}}(\mathbf{q},t)\in\mathbb{R}^{n\times 1}$ is the external load vector, obtained from a time-dependent input $\mathbf{q}(t)$.

The remainder of this note shows how these matrices are assembled from a concrete oscillator chain, how they generalize to $n$ DoFs, and how the same structure is used for linear hydrodynamics of a floating body.


---
# **2. Dual oscillator (2-DoF)**

### <span style="color:rgb(255, 192, 0)">System description</span>

Consider two masses connected to each other and to fixed walls by linear springs and viscous dampers:
![](Figs/example_2DoF.png)

- Masses $m_1$, $m_2$ move horizontally with displacements $x_1(t)$, $x_2(t)$ measured from the static equilibrium.
- Spring $k_1$ and damper $c_1$ connect $m_1$ to the left wall.
- Spring $k_2$ and damper $c_2$ connect $m_1$ to $m_2$.
- Spring $k_3$ and damper $c_3$ connect $m_2$ to the right wall.
- External forces $f_1(t)$ and $f_2(t)$ act on $m_1$ and $m_2$.

This is the simplest *coupled* linear system: motion of one mass produces a restoring and damping force on the other.

### <span style="color:rgb(255, 192, 0)">Equations of motion</span>

Newton's second law on each mass, with the internal spring and damper forces written from relative displacement and relative velocity, gives

$$
\begin{aligned}
m_1\ddot x_1 + c_1\dot x_1 + c_2(\dot x_1-\dot x_2) + k_1 x_1 + k_2(x_1-x_2) &= f_1(t), \\
m_2\ddot x_2 + c_2(\dot x_2-\dot x_1) + c_3\dot x_2 + k_2(x_2-x_1) + k_3 x_2 &= f_2(t).
\end{aligned}
$$

Collecting terms in $\ddot x_i$, $\dot x_i$ and $x_i$ produces the matrix form

$$
\mathbf{M}\ddot{\mathbf{x}}+\mathbf{C}\dot{\mathbf{x}}+\mathbf{K}\mathbf{x}=\mathbf{f}(t),
$$

that is

$$
\begin{bmatrix}
m_1 & 0 \\
0 & m_2
\end{bmatrix}
\begin{bmatrix}
\ddot x_1 \\
\ddot x_2
\end{bmatrix} +
\begin{bmatrix}
c_1+c_2 & -c_2 \\
-c_2 & c_2+c_3
\end{bmatrix}
\begin{bmatrix}
\dot x_1 \\
\dot x_2
\end{bmatrix} +
\begin{bmatrix}
k_1+k_2 & -k_2 \\
-k_2 & k_2+k_3
\end{bmatrix}
\begin{bmatrix}
x_1 \\
x_2
\end{bmatrix} =
\begin{bmatrix}
f_1(t) \\
f_2(t)
\end{bmatrix}.
$$

The displacement, velocity, acceleration and force vectors are

$$
\mathbf{x}=\begin{bmatrix}x_1\\
x_2\end{bmatrix},\qquad
\dot{\mathbf{x}}=\begin{bmatrix}\dot x_1\\
\dot x_2\end{bmatrix},\qquad
\ddot{\mathbf{x}}=\begin{bmatrix}\ddot x_1\\
\ddot x_2\end{bmatrix},\qquad
\mathbf{f}=\begin{bmatrix}f_1\\
f_2\end{bmatrix}.
$$

> [!NOTE]
> **Why the off-diagonal terms are negative**
>
>A positive displacement of $m_2$ *reduces* the stretch of spring $k_2$, so the force on $m_1$ from $k_2$ is $-k_2(x_1-x_2)$. The same coupling appears in the damping matrix. Action--reaction then forces $\mathbf{K}$ and $\mathbf{C}$ to be symmetric: $K_{12}=K_{21}=-k_2$ and $C_{12}=C_{21}=-c_2$.

> [!IMPORTANT]
> **Important**
>
>Typical properties of a well-posed linear oscillator:
>- $\mathbf{M}$ is symmetric and positive definite (here it is diagonal).
>- $\mathbf{K}$ is symmetric. If both end springs are present, $\mathbf{K}$ is also positive definite.
>- $\mathbf{C}$ is symmetric when all dampers are viscous and linear. In marine problems, $\mathbf{C}$ may later include radiation damping, which remains symmetric under potential-flow theory.

### <span style="color:rgb(255, 192, 0)">Undamped natural frequencies</span>

For free vibration with $\mathbf{C}=\mathbf{0}$ and $\mathbf{f}=\mathbf{0}$,

$$\mathbf{M}\ddot{\mathbf{x}}+\mathbf{K}\mathbf{x}=\mathbf{0}.$$

A harmonic trial solution $\mathbf{x}(t)=\boldsymbol{\phi}\thinspace e^{i\omega t}$ reduces this to the generalized eigenvalue problem

$$\bigl(\mathbf{K}-\omega^2\mathbf{M}\bigr)\boldsymbol{\phi}=\mathbf{0}.$$

Non-trivial $\boldsymbol{\phi}$ exist only if

$$\det\bigl(\mathbf{K}-\omega_n^2\mathbf{M}\bigr)=0.$$

For the dual oscillator this is

$$
\det
\begin{bmatrix}
k_1+k_2-\omega_n^2 m_1 & -k_2 \\
-k_2 & k_2+k_3-\omega_n^2 m_2
\end{bmatrix}
=0.
$$

Expanding the determinant gives a quadratic in $\omega_n^2$, with two positive roots $\omega_{n,1}<\omega_{n,2}$. Each eigenvalue has an eigenvector (mode shape) $\boldsymbol{\phi}^{(j)}$, $j=1,2$.

In the first mode the two masses typically move in phase; in the second mode they typically move out of phase. A 2-DoF system therefore has **two** natural frequencies, not one.

> [!NOTE]
> **Question**
>
>If the right-hand wall spring and damper are removed ($k_3=c_3=0$), is $\mathbf{K}$ still positive definite? What rigid-body motion appears?

> [!NOTE]
> **Question**
>
>At $\omega=0$, what does the dual-oscillator equation reduce to? Compare with the linear static problem $\mathbf{K}\mathbf{x}=\mathbf{f}$ in [[Introduction to Static and Dynamic Analysis]].


---
# **3. Three-DoF and $n$-DoF chains**

The same bookkeeping extends immediately. For three masses,
![](Figs/example_3DoF.png)
Newton's law on each mass yields

$$
\begin{aligned}
m_1\ddot x_1 + c_1\dot x_1 + c_2(\dot x_1-\dot x_2) + k_1 x_1 + k_2(x_1-x_2) &= f_1(t), \\
[4pt]
m_2\ddot x_2 + c_2(\dot x_2-\dot x_1) + c_3(\dot x_2-\dot x_3) + k_2(x_2-x_1) + k_3(x_2-x_3) &= f_2(t), \\
[4pt]
m_3\ddot x_3 + c_3(\dot x_3-\dot x_2) + c_4\dot x_3 + k_3(x_3-x_2) + k_4 x_3 &= f_3(t).
\end{aligned}
$$

In matrix form,

$$
\mathbf{M}=
\begin{bmatrix}
m_1 & 0 & 0 \\
0 & m_2 & 0 \\
0 & 0 & m_3
\end{bmatrix},
\qquad
\mathbf{x}=
\begin{bmatrix}
x_1 \\
x_2 \\
x_3
\end{bmatrix},
\qquad
\mathbf{f}=
\begin{bmatrix}
f_1 \\
f_2 \\
f_3
\end{bmatrix},
$$

$$
\mathbf{K}=
\begin{bmatrix}
k_1+k_2 & -k_2 & 0 \\
-k_2 & k_2+k_3 & -k_3 \\
0 & -k_3 & k_3+k_4
\end{bmatrix},
\qquad
\mathbf{C}=
\begin{bmatrix}
c_1+c_2 & -c_2 & 0 \\
-c_2 & c_2+c_3 & -c_3 \\
0 & -c_3 & c_3+c_4
\end{bmatrix}.
$$

The pattern is now visible: $\mathbf{M}$ is diagonal, while $\mathbf{K}$ and $\mathbf{C}$ are symmetric and **tridiagonal**. Each interior mass is coupled only to its two neighbours. An $n$-mass chain has the same structure, of size $n\times n$:

$$
\mathbf{M}=\mathrm{diag}(m_1,\ldots,m_n),
\qquad
\mathbf{x}=\begin{bmatrix}x_1\\
\vdots\\
x_n\end{bmatrix},
\qquad
\mathbf{f}=\begin{bmatrix}f_1\\
\vdots\\
f_n\end{bmatrix},
$$

$$
K_{ii}=k_i+k_{i+1},\qquad
K_{i,i+1}=K_{i+1,i}=-k_{i+1},
$$

and likewise for $\mathbf{C}$ with the $c_i$. All remaining entries are zero. The equation of motion remains

$$\mathbf{M}\ddot{\mathbf{x}}+\mathbf{C}\dot{\mathbf{x}}+\mathbf{K}\mathbf{x}=\mathbf{f}(t)\in\mathbb{R}^{n\times 1}.$$

An undamped $n$-DoF system has $n$ natural frequencies, obtained from

$$\det\bigl(\mathbf{K}-\omega_n^2\mathbf{M}\bigr)=0.$$

There are $n$ mode shapes $\boldsymbol{\phi}^{(1)},\ldots,\boldsymbol{\phi}^{(n)}$.

> [!TIP]
> **Hint**
>
>The same assembly idea appears later in the finite-element method: local spring (element) stiffnesses are added into a global matrix, and coupling lives on the off-diagonal entries. See [[Fundamentals for finite element method]] and [[Finite Element Method General]].

<span style="color:rgb(112, 48, 160)">Special cases</span>

- **No right-hand wall** ($k_{n+1}=c_{n+1}=0$): the last diagonal entries are $K_{nn}=k_n$ and $C_{nn}=c_n$. If in addition $k_1=0$, $\mathbf{K}$ is singular and a rigid-body (free--free) mode exists. This is the analogue of an unmoored floating body in surge.
- **Identical cells** ($m_i=m$, $k_i=k$, $c_i=c$): the matrices are Toeplitz, and the natural frequencies have a closed trigonometric form. This is a discrete model of a uniform bar or riser.
- **Lumped damper / TMD**: one of the masses can represent a tuned mass damper attached to a main structure. The 2-DoF dual oscillator is already that model if $m_1$ is the structure and $m_2$ is the absorber.

### <span style="color:rgb(255, 192, 0)">Marine illustration: coupled heave--pitch (2-DoF)</span>

The dual oscillator is not only a toy model. A slender floating body in head seas can often be reduced to **heave** $\eta_3$ and **pitch** $\eta_5$, which are hydrostatically and hydrodynamically coupled:

$$
\begin{aligned}
\begin{bmatrix}
M_{33}+A_{33}(\omega) & A_{35}(\omega) \\
A_{53}(\omega) & I_{55}+A_{55}(\omega)
\end{bmatrix}
\begin{bmatrix}
\ddot\eta_3(i\omega) \\
\ddot\eta_5(i\omega)
\end{bmatrix} +
\begin{bmatrix}
B_{33}(\omega) & B_{35}(\omega) \\
B_{53}(\omega) & B_{55}(\omega)
\end{bmatrix}
\begin{bmatrix}
\dot\eta_3(i\omega) \\
\dot\eta_5(i\omega)
\end{bmatrix}
\\
{}+
\begin{bmatrix}
C_{33} & C_{35} \\
C_{53} & C_{55}
\end{bmatrix}
\begin{bmatrix}
\eta_3(i\omega) \\
\eta_5(i\omega)
\end{bmatrix} =
\begin{bmatrix}
f_3(i\omega) \\
f_5(i\omega)
\end{bmatrix}.
\end{aligned}
$$

Here $M_{33}=m$ (displaced mass) and $I_{55}$ is the pitch inertia. The off-diagonal restoring $C_{35}=C_{53}$ is the hydrostatic heave--pitch coupling (non-zero when the centre of flotation is not at the origin). The same assembly rule as in the mass chain applies: diagonal terms are “self” inertia / damping / stiffness; off-diagonal terms are the coupling. This $2\times 2$ system is the heave--pitch block of

$$\bigl[\mathbf M_{rb}+\mathbf{A}(\omega)\bigr]\ddot{\boldsymbol{\eta}}(i\omega)+\mathbf{B}(\omega)\dot{\boldsymbol{\eta}}(i\omega)+\mathbf{C}\boldsymbol{\eta}(i\omega)=\mathbf f_{\mathrm{exc}}(i\omega).$$

Extending to the full 6-DoF vessel is only a larger matrix of the same kind (Section 5).


---
# **4. Frequency-domain solution and the transfer-function matrix**

### <span style="color:rgb(255, 192, 0)">Fourier transform of the matrix equation</span>

Assume zero initial conditions, or consider the steady-state particular solution. The Fourier transform of $\mathbf{x}(t)$ is $\mathbf{x}(i\omega)$, and

$$
\mathcal{F}\lbrace\dot{\mathbf{x}}\rbrace=i\omega\thinspace\mathbf{x}(i\omega),\qquad
\mathcal{F}\lbrace\ddot{\mathbf{x}}\rbrace=-\omega^2\mathbf{x}(i\omega).
$$

The time-domain equation then becomes

$$\bigl[-\omega^2\mathbf{M}+i\omega\mathbf{C}+\mathbf{K}\bigr]\mathbf{x}(i\omega)=\mathbf{f}(i\omega).$$

The complex matrix in brackets is the **dynamic stiffness** (impedance) matrix

$$\mathbf{Z}(i\omega)=-\omega^2\mathbf{M}+i\omega\mathbf{C}+\mathbf{K}\in\mathbb{C}^{n\times n}.$$

Provided $\mathbf{Z}(i\omega)$ is invertible,

$$\mathbf{x}(i\omega)=\mathbf{Z}(i\omega)^{-1}\mathbf{f}(i\omega)=\mathbf{H}(i\omega)\thinspace\mathbf{f}(i\omega).$$

The **transfer-function matrix** (receptance) is therefore

$$\mathbf{H}(i\omega)=\bigl[-\omega^2\mathbf{M}+i\omega\mathbf{C}+\mathbf{K}\bigr]^{-1}\in\mathbb{C}^{n\times n}.$$

The entry $H_{jk}(i\omega)$ is the complex displacement in DoF $j$ due to a unit harmonic force in DoF $k$. For $n=1$ this collapses to the scalar $H(i\omega)$ of [[Modeling single-DoF Linear System]].

The magnitude and phase of each entry are

$$
{}|H_{jk}(i\omega)|=\sqrt{\Re\lbrace H_{jk}\rbrace^2+\Im\lbrace H_{jk}\rbrace^2},\qquad
\phi_{jk}(\omega)=\arg\bigl(H_{jk}(i\omega)\bigr).
$$

Peaks of $|\mathbf{H}(i\omega)|$ occur near the damped natural frequencies. Light damping produces sharp resonant peaks; larger damping lowers and widens them, exactly as the DAF curves do in the single-DoF case.

> [!NOTE]
> **Note**
>
>$\mathbf{H}(i\omega)$ is in general a full matrix even when $\mathbf{M}$, $\mathbf{C}$ and $\mathbf{K}$ are sparse. Inverting $\mathbf{Z}$ fills in the coupling: a force applied at one mass produces motion at every mass.

### <span style="color:rgb(255, 192, 0)">State-space form (optional view)</span>

With the state vector $\mathbf{z}=\begin{bmatrix}\mathbf{x}\\ \dot{\mathbf{x}}\end{bmatrix}\in\mathbb{R}^{2n\times 1}$, the same linear system is the first-order ODE

$$\dot{\mathbf{z}}=\mathbf{F}\mathbf{z}+\mathbf{g}(\mathbf{q},t),$$

$$
\mathbf{F}=
\begin{bmatrix}
\mathbf{0} & \mathbf{I} \\
-\mathbf{M}^{-1}\mathbf{K} & -\mathbf{M}^{-1}\mathbf{C}
\end{bmatrix},
\qquad
\mathbf{g}=
\begin{bmatrix}
\mathbf{0} \\
\mathbf{M}^{-1}\mathbf f_{\mathrm{ext}}(\mathbf{q},t)
\end{bmatrix}.
$$

This is the form used for numerical time integration. The frequency-domain transfer matrix above is preferred for harmonic and spectral analysis.


---
# **5. Typical linear hydrodynamic problem**

A floating vessel is a 6-DoF rigid body. The generalized displacement is conventionally written $\boldsymbol{\eta}$ rather than $\mathbf{x}$:

$$
\boldsymbol{\eta}=
\begin{bmatrix}
\eta_1 \\
\eta_2 \\
\eta_3 \\
\eta_4 \\
\eta_5 \\
\eta_6
\end{bmatrix} =
\begin{bmatrix}
\text{surge} \\
\text{sway} \\
\text{heave} \\
\text{roll} \\
\text{pitch} \\
\text{yaw}
\end{bmatrix}
\in\mathbb{R}^{6\times 1}.
$$

In general one may keep $N_d$ DoFs (6 for one rigid body; more if several bodies are coupled). The linear hydrodynamic problem is the same matrix oscillator, with two extra physical ingredients: **frequency-dependent radiation** (added mass and wave damping) and **wave excitation**.

### <span style="color:rgb(255, 192, 0)">Frequency-domain equilibrium</span>

The linear frequency-domain equation of motion is

$$
\bigl[\mathbf M_{rb}+\mathbf{A}(\omega)\bigr]\ddot{\boldsymbol{\eta}}(i\omega)
+\mathbf{B}(\omega)\dot{\boldsymbol{\eta}}(i\omega)
+\mathbf{C}\boldsymbol{\eta}(i\omega)
=\mathbf f_{\mathrm{exc}}(i\omega).
$$

Substituting $\ddot{\boldsymbol{\eta}}(i\omega)=-\omega^2\boldsymbol{\eta}(i\omega)$ and $\dot{\boldsymbol{\eta}}(i\omega)=i\omega\boldsymbol{\eta}(i\omega)$ gives the working form

$$
\Bigl[-\omega^2\bigl(\mathbf M_{rb}+\mathbf{A}(\omega)\bigr)+i\omega\mathbf{B}(\omega)+\mathbf{C}\Bigr]\boldsymbol{\eta}(i\omega)
=\mathbf f_{\mathrm{exc}}(i\omega).
$$

If the system has $N_d$ degrees of freedom (usually 6 for a floating vessel):

- $\boldsymbol{\eta}(i\omega)\in\mathbb{C}^{N_d\times 1}$ denotes the rigid-body motions in each DoF,
- $\mathbf f_{\mathrm{exc}}(i\omega)\in\mathbb{C}^{N_d\times 1}$ denotes the wave-excitation (diffraction) loads in each DoF,

and the system matrices are

- $\mathbf M_{rb}\in\mathbb{R}^{N_d\times N_d}$ --- rigid-body mass / inertia matrix,
- $\mathbf{A}(\omega)\in\mathbb{R}^{N_d\times N_d}$ --- frequency-dependent added-mass matrix,
- $\mathbf{B}(\omega)\in\mathbb{R}^{N_d\times N_d}$ --- frequency-dependent radiation (potential) damping matrix,
- $\mathbf{C}\in\mathbb{R}^{N_d\times N_d}$ --- linear restoring matrix (hydrostatics, and linearized mooring if included).

> [!TIP]
> **Hint**
>
>$\mathbf{A}(\omega)$ and $\mathbf{B}(\omega)$ are **real** matrices that depend on the *real* frequency $\omega$. They are not written $\mathbf{A}(i\omega)$ or $\mathbf{B}(i\omega)$. The motion $\boldsymbol{\eta}(i\omega)$ and the load $\mathbf f_{\mathrm{exc}}(i\omega)$ are complex because they carry amplitude and phase. Compared with the mechanical oscillator, the effective mass $\mathbf M_{rb}+\mathbf{A}(\omega)$ and the damping $\mathbf{B}(\omega)$ change with $\omega$; that is the hydrodynamic memory effect.

Radiation loads from linear potential theory are exactly

$$\mathbf f_{\mathrm{rad}}(i\omega)=-\mathbf{A}(\omega)\ddot{\boldsymbol{\eta}}(i\omega)-\mathbf{B}(\omega)\dot{\boldsymbol{\eta}}(i\omega)\in\mathbb{C}^{N_d\times 1}.$$

Moving them to the left-hand side produces the equation above. The right-hand side $\mathbf f_{\mathrm{exc}}$ is then the **excitation** (Froude--Krylov plus diffraction), not the total hydrodynamic force.

**Structure of $\mathbf M_{rb}$ and $\mathbf{C}$**
For a rigid body, with origin at a reference point $O$,

$$
\mathbf M_{rb}=
\begin{bmatrix}
m\mathbf I_{3\times 3} & -m[\mathbf r_G]_{\times} \\
m[\mathbf r_G]_{\times} & \mathbf I_O
\end{bmatrix},
$$

where $m$ is the displaced mass, $\mathbf r_G$ is the centre-of-gravity offset from $O$, and $\mathbf I_O$ is the inertia tensor about $O$. If $O$ is the centre of gravity, the off-diagonal blocks vanish.

The hydrostatic restoring $\mathbf{C}$ is sparse. For a typical ship-like body in upright equilibrium the non-zero restoring terms are heave, roll and pitch (and the heave--pitch coupling). Surge, sway and yaw have no hydrostatic stiffness; they need mooring, DP, or they remain as rigid-body modes.

### <span style="color:rgb(255, 192, 0)">Time domain versus frequency domain</span>

| Frequency domain | Time domain (Cummins) |
| --- | --- |
| $$\Bigl[-\omega^2\bigl(\mathbf M_{rb}+\mathbf{A}(\omega)\bigr)+i\omega\mathbf{B}(\omega)+\mathbf{C}\Bigr]\boldsymbol{\eta}(i\omega)=\mathbf f_{\mathrm{exc}}(i\omega)$$ | $$\bigl(\mathbf M_{rb}+\mathbf A_{\infty}\bigr)\ddot{\boldsymbol{\eta}}(t)+\mathbf B_{\infty}\dot{\boldsymbol{\eta}}(t)+\displaystyle\int_{0}^{t}\mathbf{k}(t-\tau)\dot{\boldsymbol{\eta}}(\tau)\thinspace d\tau+\mathbf{C}\boldsymbol{\eta}(t)=\mathbf f_{\mathrm{exc}}(t)$$ |

In the time-domain (Cummins) equation:

- $\mathbf A_{\infty}=\lim_{\omega\to\infty}\mathbf{A}(\omega)$ is the infinite-frequency added mass,
- $\mathbf B_{\infty}=\lim_{\omega\to\infty}\mathbf{B}(\omega)$ is the infinite-frequency radiation damping (often $\mathbf{0}$ in potential flow),
- $\mathbf{k}(t)\in\mathbb{R}^{N_d\times N_d}$ is the **retardation (memory) kernel**,
- the excitation can itself be a convolution of the wave elevation $\zeta(t)$,

$$\mathbf f_{\mathrm{exc}}(t)=\int_{0}^{t}\mathbf{g}(t-\tau)\thinspace\zeta(\tau)\thinspace d\tau,$$

where $\mathbf{g}(t)\in\mathbb{R}^{N_d\times 1}$ is the impulse-response vector from wave elevation to excitation load (for a given heading).

The kernel is the inverse Fourier cosine transform of the radiation damping,

$$\mathbf{k}(t)=\frac{2}{\pi}\int_{0}^{\infty}\mathbf{B}(\omega)\cos(\omega t)\thinspace d\omega.$$

Ogilvie's relations then recover the frequency-dependent coefficients from the kernel:

$$
\mathbf{B}(\omega)=\int_{0}^{\infty}\mathbf{k}(t)\cos(\omega t)\thinspace dt,
\qquad
\mathbf{A}(\omega)=\mathbf A_{\infty}-\frac{1}{\omega}\int_{0}^{\infty}\mathbf{k}(t)\sin(\omega t)\thinspace dt.
$$

> [!NOTE]
> **Extension**
>
>The convolution $\int\mathbf{k}(t-\tau)\dot{\boldsymbol{\eta}}(\tau)\thinspace d\tau$ is the reason a constant-coefficient ODE is not strictly valid for radiation. For time-domain simulation the kernel is often approximated by a linear state-space model (additional fluid-memory states). Frequency-domain RAO analysis avoids this by keeping $\mathbf{A}(\omega)$ and $\mathbf{B}(\omega)$ explicitly.

### <span style="color:rgb(255, 192, 0)">RAO in the frequency domain</span>

Solving for the motion,

$$
\boldsymbol{\eta}(i\omega)
=\Bigl[-\omega^2\bigl(\mathbf M_{rb}+\mathbf{A}(\omega)\bigr)+i\omega\mathbf{B}(\omega)+\mathbf{C}\Bigr]^{-1}
\mathbf f_{\mathrm{exc}}(i\omega).
$$

The matrix

$$
\mathbf H_{f}(i\omega)
=\Bigl[-\omega^2\bigl(\mathbf M_{rb}+\mathbf{A}(\omega)\bigr)+i\omega\mathbf{B}(\omega)+\mathbf{C}\Bigr]^{-1}
\in\mathbb{C}^{N_d\times N_d}
$$

is the transfer function from **excitation force** to **motion**. It is the hydrodynamic analogue of $\mathbf{H}(i\omega)$ in Section 4, with $\mathbf{M}$ replaced by $\mathbf M_{rb}+\mathbf{A}(\omega)$ and $\mathbf{C}$ replaced by $\mathbf{B}(\omega)$.

Linear wave excitation is itself a transfer from the wave amplitude $\zeta$. For a regular wave of frequency $\omega$ and heading $\beta$,

$$\mathbf f_{\mathrm{exc}}(i\omega)=\mathbf{G}(\omega;\beta)\thinspace\zeta(i\omega),$$

where $\mathbf{G}(\omega;\beta)\in\mathbb{C}^{N_d\times 1}$ is the excitation-load transfer function (force and moment per unit wave amplitude). Then

$$
\boldsymbol{\eta}(i\omega)
=\mathbf H_{f}(i\omega)\thinspace\mathbf{G}(\omega;\beta)\thinspace\zeta(i\omega)
=\mathbf{H}(i\omega;\beta)\thinspace\zeta(i\omega).
$$

The **wave-to-motion transfer function** is

$$
\mathbf{H}(i\omega;\beta)
=\Bigl[-\omega^2\bigl(\mathbf M_{rb}+\mathbf{A}(\omega)\bigr)+i\omega\mathbf{B}(\omega)+\mathbf{C}\Bigr]^{-1}
\mathbf{G}(\omega;\beta)
\in\mathbb{C}^{N_d\times 1}.
$$

The **modulus** of each component $H_j(i\omega;\beta)$ is the **response amplitude operator (RAO)** of DoF $j$: motion amplitude per unit wave amplitude, based on first-order potential theory. The argument of $H_j$ is the phase lag relative to the wave crest at the chosen origin.

$$
\mathrm{RAO}_j(\omega;\beta)=\bigl|H_j(i\omega;\beta)\bigr|
=\frac{|\eta_j(i\omega)|}{|\zeta(i\omega)|}.
$$

> [!NOTE]
> **Note**
>
>In the single-DoF mechanical problem, $H(i\omega)$ maps force to displacement. In marine dynamics the name RAO is reserved for the map from **wave elevation** to **motion**. The two are related by $\mathbf{H}(i\omega)=\mathbf H_{f}(i\omega)\mathbf{G}(\omega)$. Never invert only the dynamic stiffness and call that matrix the RAO.

> [!NOTE]
> **Question**
>
>For which DoFs would you expect a hydrostatic restoring term in $\mathbf{C}$? For which DoFs must mooring (or DP) supply the restoring if a unique static equilibrium is required?

> [!NOTE]
> **Question**
>
>Why can heave and pitch RAOs show two resonant peaks even though each is “one” motion? (Hint: look at the off-diagonal entries of $\mathbf{A}$, $\mathbf{B}$ and $\mathbf{C}$.)


---
# **6. Using RAOs in spectral analysis**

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


---
# **7. Quick comparison**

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
# **References**

[^1]: Newman, J. N. (2018). *Marine Hydrodynamics*. The MIT Press.

[^2]: Faltinsen, O. M. (1990). *Sea Loads on Ships and Offshore Structures*. Cambridge University Press.

[^3]: DNV (2011). *DNV-RP-H103: Modelling and Analysis of Marine Operations*. DNV.
