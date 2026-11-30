
> [!NOTE]
> **Learning objective**
>
>(i) Knowing the differences between static and dynamic analysis;
>(ii) Awared of the differences between linear and nonlinear problem.

---
# **Static analysis introduction**

Static analysis is often the first step in a simulation workflow. It neglects the explicit time-dependent evolution of the system and focuses instead on the equilibrium state under prescribed external conditions. Its main purpose is to determine the initial or steady configuration of the system, which is subsequently used either as a quantity of direct interest or as the initial condition for dynamic analysis.

A static equilibrium problem can generally be expressed in residual form as

$$\mathbf{r}(\mathbf{x},\mathbf{q}) = \mathbf{0}.$$

If the residual can be separated into a term depending on the unknowns, and a term depending on the inputs, the equilibrium equation may be written as

$$\mathbf{r}(\mathbf{x},\mathbf{q}) = \mathbf{k}(\mathbf{x}) + \mathbf{g}(\mathbf{q}) = \mathbf{0}.$$

### <span style="color:rgb(255, 192, 0)">Linear static equilibrium</span>
When the operator acting on $\mathbf{x}$ is linear, there exists a matrix $\mathbf{K} \in \mathbb{R}^{n\times n}$ such that

$$\mathbf{k}(\mathbf{x}) = \mathbf{K}\mathbf{x}.$$

The equilibrium equation then becomes

$$\mathbf{K}\mathbf{x} + \mathbf{g}(\mathbf{q}) = \mathbf{0}.$$

Provided that $\mathbf{K}$ is nonsingular, the solution is obtained directly as

$$\mathbf{x} = - \mathbf{K}^{-1}\mathbf{g}(\mathbf{q}).$$

This form is the basis of many linear static problems in engineering, where $\mathbf{K}$ can be interpreted as a stiffness matrix and $\mathbf{g}(\mathbf{q}) \in \mathbb{R}^{n}$ represents externally applied loads.

A simple example is given by Hooke's law for a linear spring. Let $k$ denote the spring stiffness, $f$ the applied force, and $x$ the displacement. The static equilibrium is written as

$$f - kx = 0$$

from which the displacement follows directly as

$$x = \frac{f}{k}$$

In many practical applications, the static equilibrium equation is not linear with respect to the unknowns. This is commonly the case when the system exhibits large deformation, nonlinear constitutive behavior, contact effects, or configuration-dependent restoring forces. The static equilibrium is then written in the general form

$$\mathbf{r}(\mathbf{x},\mathbf{q}) = \mathbf{0},$$

where the residual vector $\mathbf{r}$ depends nonlinearly on $\mathbf{x}$.


### <span style="color:rgb(255, 192, 0)">Non-linear static equilibrium</span>
In contrast to the linear case, the nonlinear operator cannot generally be represented by a constant matrix multiplying the unknown vector. Instead, the equilibrium may take a form such as

$$\mathbf{k}(\mathbf{x}) + \mathbf{g}(\mathbf{q}) = \mathbf{0},$$

where $\mathbf{k}(\mathbf{x})$ is a nonlinear function of the state variables. As a result, a closed-form solution is in general not available.

For engineering systems, the nonlinear static solution is still of central importance. It often provides the equilibrium configuration about which subsequent dynamic analysis is performed. For example, in mooring systems, flexible structures, and floating bodies, the initial static configuration determines the preload, offset, and internal force distribution, which in turn influence the dynamic response under time-varying environmental loading.

A simple scalar example of nonlinear static equilibrium is

$$f - kx - \alpha x^{3} = 0,$$

where $\alpha$ is a nonlinear stiffness parameter. Such cubic restoring force can be used for describing the nonlinear behavior of mooring lines or flexible structures [^1]. The cubic term makes the equation nonlinear in $x$, and the solution can no longer be obtained by a simple inversion. This illustrates the general situation encountered in more complex multivariate systems, where nonlinear restoring terms and coupled equilibrium conditions must be solved numerically.

In matrix form, the nonlinear equilibrium problem can also be interpreted as finding the state vector $\mathbf{x}$, which satisfies the balance between internal restoring force and the externally applied load. The task is therefore transformed into a root-finding problem for the residual functions. This motivates the use of iterative numerical methods.





---
# **Dynamic analysis introduction**

Dynamic analysis concerns systems whose behavior evolves with time and is governed by differential equations. In engineering mechanics, these governing equations may be formulated as Ordinary Differential Equations (ODEs) or, for spatially distributed systems, as Partial Differential Equations (PDEs). Such formulations provide the mathematical basis for describing the time-dependent physics of the engineering system of interest.

In this course, the focus is placed on the dynamic responses of floating systems, for which the governing dynamics are primarily formulated in an ODE framework. This formulation has been widely adopted in offshore and marine engineering practice. Efficient solution of such ODE systems is of importance in coupled time-domain simulations, especially when hydrodynamic loading must be resolved under stochastic environmental conditions.

The general form of ODEs is often formulated as

$$\frac{d\mathbf{z}}{dt}=\dot{\mathbf{z}} = f(\mathbf{z}, \mathbf{q(t)}, t)$$

In the classical treatment of floating-system dynamics, developing and solving linear ODE models have long served as the standard approach. These models are commonly expressed as second-order equations of motions, in which the hydrodynamic effects are represented through coefficients derived from potential-flow theory, including contributions from radiation and diffraction [^2]. Under linear assumptions, the governing equations may admit closed-form or semi-analytical solutions in the frequency domain, which makes them highly attractive for stochastic response analysis and resonance assessment due to their computational efficiency. This approach is still favored in the industry, as supported by the guideline DNV-RP-H103 [^3].

However, for realistic floating systems, nonlinear effects often become significant and are considered within the ODEs, where the nonlinearities may exist in the damping, restoring forces, excitation forces, etc. Once such nonlinear terms are introduced, closed-form solutions are generally no longer available, and the system responses often, instead, are obtained through numerical integration in time domain. 

This section therefore introduces the ODE-based dynamic formulations considered in this thesis. The presentation begins with linear dynamic models and then proceeds to their nonlinear extensions. Finally, the numerical approaches employed to solve these equations are outlined.

### <span style="color:rgb(255, 192, 0)">Linear ODE-based dynamics</span>
A linear ODE has a form of

$$\dot{\mathbf{z}} = \mathbf{F} \mathbf{z} + g(\mathbf{q}(t))$$

The $\mathbf{z}$ here is a generalized state vector augmented with any solved states of a dynamic system, $\dot{\mathbf{z}}$ is the time derivative any state in $\mathbf{z}$, and $\mathbf{F}$ is linear operator, being a matrix, and $g(\mathbf{q}(t))$ is a function of the input vector $\mathbf{q}(t)$, the input vector $\mathbf{q}(t)$ is the exogenous input vector, and its transformation $g(\mathbf{q}(t))$ is linearly correlated with the state vector $\mathbf{z}$.

We consider a rigid body dynamic system, where the terms are found as

$$
\begin{aligned}
\mathbf{F} &= \begin{bmatrix} \mathbf{0} & \mathbf{I} \\
-\mathbf M_g^{-1} \mathbf K_g & -\mathbf M_g^{-1} \mathbf C_g \end{bmatrix} \\
\mathbf{g}(\mathbf{q}(t)) &= \begin{bmatrix} \mathbf{0} \\
\mathbf M_g^{-1} \mathbf f_{\mathrm{ext}}(\mathbf{q}(t)) \end{bmatrix}
\end{aligned}
$$

And we can have the state vector $\mathbf{z}$ as

$$
\mathbf{z} = \begin{bmatrix} \mathbf{x} \\
\dot{\mathbf{x}} \end{bmatrix}
$$

Then, the dynamic behavior of a linear mechanical system is commonly described by the second-order matrix equation

$$\mathbf M_g \ddot{\mathbf{x}}(t) + \mathbf C_g \dot{\mathbf{x}}(t) + \mathbf K_g \mathbf{x}(t) = \mathbf f_{\mathrm{ext}}(\mathbf{q}(t)) = \mathbf f_{\mathrm{ext}}( \mathbf{q}, t)$$

where $\mathbf{x}(t)$ denotes the vector of generalized displacements, $\dot{\mathbf{x}}(t)$ and $\ddot{\mathbf{x}}(t)$ are the corresponding velocity and acceleration vectors, $\mathbf M_g$ is the generalized mass matrix, $\mathbf C_g$ is the generalized damping matrix, $\mathbf K_g$ is the generalized stiffness matrix, and $\mathbf f_{\mathrm{ext}}(\mathbf{q}(t))$ is the external load vector, calculated with a time-dependent input vector $\mathbf{q}(t)$.

If $\mathbf f_{\mathrm{ext}}(\mathbf{q}(t))$ can be expanded in a Fourier series, as

$$\mathbf f_{\mathrm{ext}}(\mathbf{q}(t)) = \sum_{j=1}^{N} \Re\lbrace\mathbf f_{a,j} e^{i(\omega_j t + \theta_{j})}\rbrace,$$

where $\mathbf f_{a,j}$ is the amplitude of the external load at angular frequency $\omega_j$, and $\theta_{j}$ is the initial phase angle. It leads to a particular solutions of harmonic form at angular frequency $\omega_i$, and the displacement may be written as

$$\mathbf{x}(\omega_j) = \Re\lbrace\mathbf x_{a,j} e^{i(\omega_j t + \phi_{j} + \theta_{j})}\rbrace,$$

where $\phi_{j}$ is the phase angle difference, $x_a$ is the amplitude of the displacement.
Then, after using Fourier transform, we get the frequency-domain representation as

$$\left[ -\omega^2 \mathbf M_g + i\omega \mathbf C_g + \mathbf K_g \right] \mathbf{x}(\omega) = \mathbf f_{\mathrm{ext}}(\omega).$$

> [!NOTE]
> **Extension**
>
> Upon this equation, the equations of motion for offshore floating systems should incorporate the hydrodynamic load effects. In conventional linear potential-flow-based marine dynamics, the structural inertia is supplemented by frequency-dependent hydrodynamic added mass, and the linear damping contributions are formulated with frequency-dependent potential damping.
>
> $$\mathbf f_{\text{rad}}(i\omega) = -\mathbf{A}(\omega)\ddot{\mathbf{x}}(i\omega) - \mathbf{B}(\omega)\dot{\mathbf{x}}(i\omega) \in \mathbb{C}^{N_d \times 1}$$
>
> The frequency-domain equation is therefore often written as
>
> $$\left[ -\omega^2\bigl(\mathbf{M}+\mathbf A_{p}(\omega)\bigr) + i\omega \mathbf B_{p}(\omega) + \mathbf{C} \right] \mathbf{x}(\omega) = \mathbf f_{\mathrm{ext}}(\omega),$$
>
> where $\mathbf{M}$ is the structural mass matrix, $\mathbf A_{p}(\omega)$ is the frequency-dependent added mass matrix, $\mathbf B_{p}(\omega)$ is the frequency-dependent potential damping matrix, and $\mathbf C_l$ is the linear restoring matrix, typically including hydrostatic and other linearized stiffness contributions.
> And we can further have the frequency-domain solution as
>
> $$\mathbf{x}(\omega) = \left[ -\omega^2\bigl(\mathbf{M}+\mathbf A_{p}(\omega)\bigr) + i\omega \mathbf B_{p}(\omega) + \mathbf C_l \right]^{-1} \mathbf f_{\mathrm{ext}}(\omega),$$
>
> Here, before the introduction of the non-linearity, the time-domain form of this linear dynamic system should be mentioned. The equation can be denoted as
>
> $$\bigl(\mathbf{M}+\mathbf A_{p,\infty}\bigr) \ddot{\mathbf{x}} + \mathbf B_{p,\infty} \dot{\mathbf{x}} + \mathbf C_l \mathbf{x} = \mathbf f_{\mathrm{ext}}( \mathbf{q}, t)-\int_{0}^{t}\mathbf{k}(t-\tau)\dot{\mathbf{x}}(\tau)d\tau$$
>
> where $\mathbf{k}(t-\tau)$ is the retardation kernel function of the system, which is produced, when taking the inverse Fourier transform, at the term of the frequency-domain kernel function $\mathbf{k}(\omega) = \mathbf A_{p}(\omega) + i\omega \mathbf B_{p}(\omega)$. In addition to the retardation kernel function, the inverse Fourier transform also produces the added mass kernel function at infinite frequency as $\mathbf A_{p,\infty}$ and $\mathbf B_{p,\infty}$ respectively.

### <span style="color:rgb(255, 192, 0)">Non-linear ODE-based dynamics</span>

The general form of a non-linear ODE is often formulated as

$$\dot{\mathbf{z}} = f(\mathbf{z}, \mathbf{q}, t)$$

$f(\mathbf{z}, \mathbf{q}, t)$ is often called the Right Hand Side (RHS) function of the ODE, which is evaluated recursively at discrete time steps during numerical integration.
And if we can separate the function $f(\mathbf{z}, t)$ into two parts, one is still a linear transition and the other is the non-linear part, we can have the following form:

$$\dot{\mathbf{z}} = \mathbf{F} \mathbf{z} + g(\mathbf{z}, \dot{\mathbf{z}}, \mathbf{q}, t)$$

If we can write the linear part as

$$
\mathbf{F} = \begin{bmatrix} \mathbf{0} & \mathbf{I} \\
-\mathbf M_g^{-1} \mathbf K_g & -\mathbf M_g^{-1} \mathbf C_g \end{bmatrix}
$$

for $\mathbf{z} = [\mathbf{x}, \dot{\mathbf{x}}]^T$, we have the second-order form as

$$\mathbf M_g \ddot{\mathbf{x}} + \mathbf C_g \dot{\mathbf{x}} + \mathbf K_g \mathbf{x} = \mathbf{g}\bigl(\mathbf{x},\dot{\mathbf{x}}, \ddot{\mathbf{x}}, \mathbf{q}, t\bigr)$$

where $\mathbf{g}(\mathbf{x}, \dot{\mathbf{x}}, \ddot{\mathbf{x}}, \mathbf{q}, t)$ represents the general non-linear internal force vector, which may include non-linear damping, stiffness, geometric effects, fluid--structure interaction, contact, or other non-linear contributions. In this term, $\ddot{\mathbf{x}}$ is usually the unknown value of physical meaning--acceleration. It is often not directly involved in other calulation, but it is the key to the solution of the equation. Therefore, the $\mathbf{g}(\mathbf{x}, \dot{\mathbf{x}}, \ddot{\mathbf{x}}, \mathbf{q}, t)$ is often written as $\mathbf{g}(\mathbf{x}, \dot{\mathbf{x}}, \mathbf{q}, t)$.

> [!NOTE]
> **Extension**
>
> Furthermore, considering extending the dynamic equations of a marine system, we can have the non-linear equation as
>
> $$\bigl(\mathbf{M}+\mathbf A_{p,\infty}\bigr) \ddot{\mathbf{x}} + \mathbf B_{p,\infty} \dot{\mathbf{x}} + \mathbf C_l \mathbf{x} = \mathbf f_{\mathrm{ext}}( \mathbf{q}, t)-\int_{0}^{t}\mathbf{k}(t-\tau)\dot{\mathbf{x}}(\tau)d\tau + \mathbf{g'}(\mathbf{x}, \dot{\mathbf{x}}, \mathbf{q}, t)$$
>
> This is general form of the equations of motions in the context of marine dynamics. The linear part is governed by the 1st order potential theory, but the non-linear part may recursively include the unknown state values $\ddot{\mathbf{x}}$ and $\dot{\mathbf{x}}$. The term $\mathbf{g'}(\mathbf{x}, \dot{\mathbf{x}}, \mathbf{q}, t)$ is the non-linear part of the equation, which may involve higher order effects such as $\dot{\mathbf{x}}^2$, ${\mathbf{x}}^3$, or recursively hybriding with exogenous input $\mathbf{q}(t)$ such as $|\mathbf{v} - \dot{\mathbf{x}}|(\mathbf{v} - \dot{\mathbf{x}}), \mathbf{v} \in \mathbf{q}$. The non-linear term often brings the complexity to the numerical integration, requiring more simulation time and resources.


---
> [!IMPORTANT]
> **Important**
>
>(1) A dynamic system can be described by 
>
>$$\frac{d\mathbf{z}}{dt}=\dot{\mathbf{z}} = f(\mathbf{z}, \mathbf{q(t)}, t)$$
>
>If the objective is to find the equilibrium when $\mathbf{q(t)} = \mathbf q_0$, neglecting the dynamic oscillations, we have:
>
>$$\mathbf{0} =\dot{\mathbf{z}} = f(\mathbf{z}, \mathbf q_0).$$
>
>$f(\mathbf{z}, \mathbf q_0)=\mathbf{0}$ becomes the static equilibrium for solving. 




---
# **References**

[^1]: Low, Y. M., and Langley, R. S. (2008). Understanding the Dynamic Coupling Effects in Deep Water Floating Structures Using a Simplified Model. *Journal of Offshore Mechanics and Arctic Engineering*, 130(031007). [doi:10.1115/1.2904951](https://doi.org/10.1115/1.2904951)

[^2]: Newman, J. N. (2018). *Marine Hydrodynamics*. The MIT Press.

[^3]: DNV (2011). *DNV-RP-H103: Modelling and Analysis of Marine Operations*. DNV.
