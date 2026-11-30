
---
# **Problem 1: Solving the linear static equilibrium**

![](figs/vessel_roll.png)

A floating vessel has displacement weight as

$$ \Delta = 5.0\times 10^6\ \text{kg}$$

and a transverse metacentric height

$$ GM = 1.5\ \text{m}. $$

A steady transverse wind acts on the exposed side area of the vessel. The projected wind area is

$$ A_w = 800\ \text{m}^2, $$

with its center of pressure located $h=8\ \text{m}$ above the vessel's center of lateral resistance. The wind speed is

$$ V_w=25\ \text{m/s}. $$

Assume air density $\rho_a=1.225\ \text{kg/m}^3$ and wind-force coefficient $C_D=1.2$.
The wind force may be approximated by

$$ F_w=\frac12\rho_a C_D A_w V_w^2. $$

The corresponding heeling moment is

$$ M_w=F_w h. $$

For a small heel angle $\phi$, approximate the vessel's hydrostatic restoring moment as

$$ M_R=\Delta g\thinspace GM\sin\phi \approx \Delta g\thinspace GM\thinspace\phi. $$

> [!NOTE]
> **Question**
>
> The challenge is about finding out the static equilibrium heel angle of the vessel under the wind load. Also please assess whether the small-angle approximation is reasonable for the resulting equilibrium. ( **Minimum required $GM$** to keep the heel below, say, $5^\circ$)


---
# **Problem 2: Dynamics of linear one DoF system**

### *A)*
Figure 1 below shows the simple dynamic system with one degree of freedom. The system is exposed to sinusoidal excitation external force:

$$x(t) = x_0 sin(\omega t)$$

![](../01_modeling%20floating%20system/Figs/massSpring1.png)
The particular solution of the response has the form: .

$$y_p = y_0 sin(\omega t-\phi)$$

*1)*
> [!NOTE]
> **Question**
>
>Please use direct method to derive the formulation for DAF (dynamic amplification factor) and the phase angle between the response and the force.


*2)*
> [!NOTE]
> **Question**
>
>What is the difference among the transfer function, the amplitude of the transfer function and the DAF?


3)
> [!NOTE]
> **Question**
>
>Three independent single-DoF linear dynamic equilibriums were found from a floating offshore wind system about different important responses:
>
>$$
>\begin{aligned}
>& \ddot x_1 +  0.8\dot x_1 + 0.0025x_1 = f_1 \\
>& \ddot x_2 +  0.1\dot x_2 + 0.36x_2 = f_2 \\
>& \ddot x_3 +  35\dot x_3 + 900x_3 = f_3 \\
>\end{aligned}
>$$
>
>The excitation $f_1, f_2, f_3$ are all harmonic loads with periods within $8-12 s$. Please find out which equation reveals a dynamic process close to resonance?


---
# Problem 3: Dynamics of Multi DoF system

![](../01_modeling%20floating%20system/Figs/example_2DoF.png)

> [!NOTE]
> **Question**
>
> **1)**
> Please set up the equations for dynamic equilibrium of this dual-mass-spring-damper system, and write the equations in the linear-algebra manner. 


> [!NOTE]
> **Question**
>
> **2)** 
> If the right-hand-side's connection to the wall is removed, how would if affect the matrix of $\mathbf{C}$ and $\mathbf{K}$?


> [!NOTE]
> **Question**
>
> **3)** 
> If both the left and right-hand-side's connection to the wall are removed, how would if affect the matrix of $\mathbf{C}$ and $\mathbf{K}$? If assume the system can be simplified to quasi-static, please (i) provide the linear-algebra equations for that, (ii) tell if the equation is solvable, (iii) and tell about what it means for the system (the possible behavior of the coupled system).
