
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


> [!TIP]
> **Solution**

**Step (1) Wind force**
The transverse wind force is

$$ F_w=\frac12\rho_a C_D A_w V_w^2. $$

Substituting

$$ \rho_a=1.225\ \mathrm{kg/m^3},\quad C_D=1.2,\quad A_w=800\ \mathrm{m^2},\quad V_w=25\ \mathrm{m/s}, $$

gives

$$ F_w = \frac12(1.225)(1.2)(800)(25^2). $$

We obtain

$$ \boxed{F_w=367\thinspace500\ \mathrm{N}} $$

or approximately

$$ \boxed{F_w=367.5\ \mathrm{kN}}. $$

**Step (2) Wind-induced heeling moment**
The wind acts at a lever arm

$$ h=8\ \mathrm{m}. $$

Therefore, the moment can be noted as

$$ M_w=F_wh $$

and hence

$$ M_w = 367\thinspace500\times8 = 2.94\times10^6\ \mathrm{N\thinspace m}. $$

Thus,

$$ \boxed{M_w=2.94\ \mathrm{MN\thinspace m}}. $$

This moment tends to rotate, or **heel**, the vessel.


**Step (3) Hydrostatic restoring moment**
For a vessel with positive metacentric height $GM$, the hydrostatic restoring moment is

$$ M_R=\Delta g\thinspace GM\sin\phi. $$

Here,

$$ \Delta=5.0\times10^6\ \mathrm{kg}, $$

$$ g=9.81\ \mathrm{m/s^2}, $$

and

$$ GM=1.5\ \mathrm{m}. $$

Therefore,

$$ M_R = (5.0\times10^6)(9.81)(1.5)\sin\phi. $$

The coefficient is

$$ (5.0\times10^6)(9.81)(1.5) = 7.3575\times10^7. $$

So

$$ M_R = 73.575\times10^6\sin\phi \quad\mathrm{N\thinspace m}. $$

**Step (4) Static equilibrium**
At static equilibrium,

$$ M_w=M_R. $$

Therefore,

$$ 2.94\times10^6 = 73.575\times10^6\sin\phi. $$

Hence,

$$ \sin\phi = \frac{2.94}{73.575} \approx0.03996. $$

Thus,

$$ \phi = \sin^{-1}(0.03996) \approx0.03997\ \mathrm{rad}. $$

Converting to degrees,

$$ \phi = 0.03997\frac{180}{\pi} \approx2.29^\circ. $$

So the equilibrium heel angle is

$$ \boxed{\phi\approx2.29^\circ}. $$

**Additional Step--Check the small-angle approximation**
For small angles,

$$ \sin\phi\approx\phi, $$

so we could instead write

$$ M_R\approx \Delta gGM\phi. $$

This gives

$$ \phi = \frac{2.94\times10^6} {73.575\times10^6} = 0.03996\ \mathrm{rad} $$

or

$$ \boxed{\phi\approx2.29^\circ}. $$

The two solutions are essentially identical because $2.29^\circ$ is quite small.


**Step(5) Comparison to design reference**
The statics can therefore be summarized as

$$ \boxed{ \underbrace{F_wh}_{\text{wind heeling moment}} = \underbrace{\Delta gGM\sin\phi}_{\text{hydrostatic restoring moment}} } $$

with

$$ \boxed{ F_w=367.5\ \mathrm{kN},\qquad M_w=2.94\ \mathrm{MN\thinspace m},\qquad \phi=2.29^\circ. } $$

Physically, the vessel initially rotates under the wind load, but as it heels, the separation between its **center of gravity $G$** and the shifted line of action of buoyancy generates a restoring moment. Static equilibrium occurs at about $2.3^\circ$, where these two moments exactly balance. 

$2.3^\circ$ is less than the requirement $5^\circ$, it can be concluded that the designed $GM$ satisfies the requirement of the design if wind speed $V_w=25 m/s$ is the load case at limit state.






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


> [!TIP]
> **Solution**

>A linear dynamic system is noted as
>
>$$m\ddot y(t) + c \dot y(t) + k y(t) = x(t)$$
>
>where $x(t) = x_0 sin(\omega t)$.
>The particular solution is noted as
>
>$$y_p = y_0 sin(\omega t-\phi)$$
>
$$y_0 = \frac{x_0}{\sqrt{(k-m \omega^2)^2 + c^2\omega^2}}$$

>The DAF is found as 
>
>$$DAF = \frac{k}{\sqrt{(k-m \omega^2)^2 + c^2\omega^2}}$$
>
>The phase angle is found by
>
>$$tan \phi = \frac{c\omega}{k-m\omega^2}$$



*2)*
> [!NOTE]
> **Question**
>
>What is the difference among the transfer function, the amplitude of the transfer function and the DAF?

> [!TIP]
> **Solution**
>
> $||H(\omega)||$ is real, the transfer function $H(\omega)$ is complex. $DAF = k||H(\omega)||$, it is also real quantity. 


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

> [!TIP]
> **Solution**

The system has damping, the damped natural period can be solved as $2\pi/(\sqrt{(1-\zeta^2)k/m}$ for $\zeta < 1$

Your proposed solution needs one important correction: the formula

For

$$ \ddot x+c\dot x+kx=f, $$

we have $m=1$, so

$$ \omega_n=\sqrt{k},\qquad \zeta=\frac{c}{2\sqrt{k}}. $$

The harmonic loads have periods

$$ T_f=8\text{--}12\ {\rm s}, $$

corresponding to

$$ \omega_f=\frac{2\pi}{T_f} =0.524\text{--}0.785\ {\rm rad/s}. $$

**Equation 1**

$$ \ddot x_1+0.8\dot x_1+0.0025x_1=f_1. $$

Its undamped natural frequency is

$$ \omega_{n1}=\sqrt{0.0025}=0.05\ {\rm rad/s}, $$

and

$$ \zeta_1=\frac{0.8}{2(0.05)}=8. $$

Thus the system is **strongly overdamped**. There is no damped natural period in the usual oscillatory sense. Furthermore, the load frequency is much larger than the undamped natural frequency, approximately by 10 times. This means that even if the system lacks damping, the relatively high-frequency load may not cause resonance. The system may not have obvious dynamic responses at its steady state.

**Equation 2**

$$ \ddot x_2+0.1\dot x_2+0.36x_2=f_2. $$

Here,

$$ \omega_{n2}=\sqrt{0.36}=0.6\ {\rm rad/s}, $$

and

$$ \zeta_2 = \frac{0.1}{2(0.6)} = 0.0833. $$

This is lightly damped. The damped natural frequency is

$$ \omega_{d2} = \omega_{n2}\sqrt{1-\zeta_2^2} \approx0.598\ {\rm rad/s}, $$

giving

$$ T_{d2} = \frac{2\pi}{0.598} \approx10.5\ {\rm s}. $$

This is directly inside the excitation-period range $8\text{--}12$ s.
Therefore,

$$ \boxed{\text{Equation 2 is close to resonance and definitely requires dynamic analysis.}} $$

**Equation 3**

$$ \ddot x_3+35\dot x_3+900x_3=f_3. $$

Its natural frequency is

$$ \omega_{n3}=\sqrt{900}=30\ {\rm rad/s}, $$

and

$$ \zeta_3 = \frac{35}{2(30)} = 0.583. $$

Its damped natural frequency is

$$ \omega_{d3} = 30\sqrt{1-0.583^2} \approx24.37\ {\rm rad/s}, $$

so natural period is

$$ T_{d3} = \frac{2\pi}{24.37} \approx0.258\ {\rm s}. $$

Compared with the $8\text{--}12$ s excitation,

$$ \frac{\omega_f}{\omega_{n3}} \approx0.017\text{--}0.026. $$

Thus the load varies extremely slowly relative to the natural dynamics. Equation 3 can usually be treated as **quasi-static**:

$$ 900x_3\approx f_3. $$



---
# Problem 3: Dynamics of Multi DoF system

![](../01_modeling%20floating%20system/Figs/example_2DoF.png)

> [!NOTE]
> **Question**
>
> **1)**
> Please set up the equations for dynamic equilibrium of this dual-mass-spring-damper system, and write the equations in the linear-algebra manner. 


> [!TIP]
> **Solution**

The dynamic equilibrium can be obtained as

$$
\begin{aligned}
m_1\ddot x_1 + c_1\dot x_1 + c_2(\dot x_1-\dot x_2) + k_1 x_1 + k_2(x_1-x_2) &= f_1(t), \\
m_2\ddot x_2 + c_2(\dot x_2-\dot x_1) + c_3\dot x_2 + k_2(x_2-x_1) + k_3 x_2 &= f_2(t).
\end{aligned}
$$

It can be further organized in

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




> [!NOTE]
> **Question**
>
> **2)** If the right-hand-side's connection to the wall is removed, how would if affect the matrix of $\mathbf{C}$ and $\mathbf{K}$?

> [!TIP]
> **Solution**

The dynamic equilibrium can be re-established as

$$
\begin{aligned}
m_1\ddot x_1 + c_1\dot x_1 + c_2(\dot x_1-\dot x_2) + k_1 x_1 + k_2(x_1-x_2) &= f_1(t), \\
m_2\ddot x_2 + c_2(\dot x_2-\dot x_1)  + k_2(x_2-x_1)  &= f_2(t).
\end{aligned}
$$

without the $k_3$ and $c_3$. Then, the matrix form can be obtained as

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
-c_2 & c_2
\end{bmatrix}
\begin{bmatrix}
\dot x_1 \\
\dot x_2
\end{bmatrix} +
\begin{bmatrix}
k_1+k_2 & -k_2 \\
-k_2 & k_2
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




> [!NOTE]
> **Question**
>
> **3)** If both the left and right-hand-side's connection to the wall are removed, how would if affect the matrix of $\mathbf{C}$ and $\mathbf{K}$? If assume the system can be simplified to quasi-static, please (i) provide the linear-algebra equations for that, (ii) tell if the equation is solvable, (iii) and tell about what it means for the system (the possible behavior of the coupled system).

> [!TIP]
> **Solution**

i) If left wall and connections are removed also, the dynamic equilibrium will not include terms with
$k_1$ and $c_1$. It becomes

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
c_2 & -c_2 \\
-c_2 & c_2
\end{bmatrix}
\begin{bmatrix}
\dot x_1 \\
\dot x_2
\end{bmatrix} +
\begin{bmatrix}
k_2 & -k_2 \\
-k_2 & k_2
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

If the problem can be assumed to be quasi-static, the dynamic effects will be not of interest, with only static displacements being considered as

$$
\begin{bmatrix}
k_2 & -k_2 \\
-k_2 & k_2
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

ii) For this martix form linear equation, the stiffness matrix should satisfy the condition

$$
\det \left (\begin{bmatrix}
k_2 & -k_2 \\
-k_2 & k_2
\end{bmatrix} \right) \neq 0
$$

the determinant of the matrix to be non-zero, in order to make sure the equation has unique solutions. 
But it is found that the determinant is zero for this case. This means that there exist  infinite solutions for this equation.

iii) This system may move to any possible location when there is slight excitation, due to lacking of constraints to it. There is inner oscillation with the spring $k_2$, but they can move anywhere globally.  