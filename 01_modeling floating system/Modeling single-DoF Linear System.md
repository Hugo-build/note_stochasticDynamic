

> [!NOTE]
> **Learning objective**
>
>(i) Aware of how to write the dynamic equilibrium of floating vessels.
>(ii) Deriving the transfer functions and DAFs, knowing the meaning of each term.
>(iii) Understanding the terms such as natural frequency, damping ratio, magnitude and phase of transfer function, etc..
>(iv) Knowing the condition that quasi-static analysis applys to a dynamic system.


# **Why modeling dynamics**

Structures are exposed to dynamic (time variable) loads, e.g, wave loads.
Dynamic effects need to be considered when designing the structural components.
Complicated systems are normally non-linear, but some systems can be considered as linear systems with proper assumptions.

A floating vessel with 6 degrees of freedom (DoFs) is shown as bellow

![](Figs/ship6dof.png)


A marine vessel or other types of floating structures may oscillate in these DoFs when they are under environmental loads. We need to model this in our design and monitoring. 

The linear assumption differs with different scenarios, but the objective is the same, to establish  linear second order inhomogeneous equations. Such equations have analytical solutions, which enable fast calculation of the dynamic responses in a frequency domain (or Laplace domain). 

The study will start from a simple case with a single DoF system to illustrate how the numerical model is built mathematically. 


---
# **Pre-knowledge**

##### <span style="color:rgb(0, 176, 240)">Laplace Transform</span>

The Laplace Transform $F(s)$ of a function $f(t)$ is defined as:

$$F(s) = \mathcal{L}\left\lbrace f(t)\right\rbrace= \int_{-\infty}^{\infty} f(t) e^{-st} dt$$

Where $s = \sigma + i\omega$ is a complex number.

The inverse Laplace Transform is:

$$f(t) =\mathcal{L^{-1}}\left\lbrace F(s)\right\rbrace= \frac{1}{2\pi i} \int_{\sigma-i\infty}^{\sigma+i\infty} F(s) e^{st} ds$$



##### <span style="color:rgb(0, 176, 240)">Fourier Transform</span>

If we substitute $s= \sigma + i\omega$ , and treat $\sigma$ as zero, we can obtain the Fourier Transform $F(\omega)$ of a function $f(t)$ is defined as:

$$F(i\omega) =  \mathcal{F}\left\lbrace f(t)\right\rbrace =\int_{-\infty}^{\infty} f(t) e^{-i\omega t} dt$$

The inverse Fourier Transform is:

$$f(t) = \mathcal{F^{-1}}\left\lbrace F(i\omega)\right\rbrace=\frac{1}{2\pi} \int_{-\infty}^{\infty} F(i\omega) e^{i\omega t} d\omega$$



##### <span style="color:rgb(0, 176, 240)">Natural Frequency</span>

If we have a mass-spring system is a fundamental mechanical system consisting of:
- A mass ($m$)
- A linear spring with stiffness ($k$)

The natural frequency:

$$\omega_n = \sqrt{\frac{k}{m}}$$

##### <span style="color:rgb(0, 176, 240)">Damping Ratio</span>

The damping ratio:

$$\zeta = \frac{c}{2\sqrt{mk}} = \frac{c}{2m\omega_n}$$


$c_{cr} = 2\sqrt{mk}$ is so-called critical damping.




---
# **1. Single DoF  Linear System**

> [!IMPORTANT]
> **Summary**
>
> A Linear System can be described by an operator $H$, which maps the input $x$ as a function to the output $y$.
> A Linear System can map a scaled input $a\hspace{0.28em}x$ to an output $a\hspace{0.28em}y$ likewise scaled by the same factor $a$. 
> For linear dynamic systems, the principle of linear superposition is valid. 


### <span style="color:rgb(255, 192, 0)">Linear Mass-Spring-Damper System Analysis</span>


![](Figs/massSpring1.png)



**System Description:**

The linear mass-spring-damper system is a fundamental mechanical system consisting of:
- A mass ($m$)
- A linear spring with stiffness ($k$)
- A linear damper with damping coefficient ($c$)

**Governing Equation:**
The equation of motion for a mass-spring-damper system is:

$$m\ddot{x} + c\dot{x} + kx = F(t)$$

where:
- $x$ is the displacement
- $\dot{x}$ is the velocity
- $\ddot{x}$ is the acceleration
- $F(t)$ is the external force

The equation is identified as a 2nd order linear inhomogeneous equation, as we learned in calculus -- https://salfordphysics.com/gsmcdonald/H-Tutorials/second-order-differential-equations-inhomog.pdf


**Energy Analysis:**
The total mechanical energy of the system is:

$$E = \frac{1}{2}m\dot{x}^2 + \frac{1}{2}kx^2$$

The rate of energy dissipation due to damping is:

$$\frac{dE}{dt} = -c\dot{x}^2$$

The amplitude decreases exponentially in the underdamped case, which will be discussed later. 


**General Solution Form**
The complete solution to the inhomogeneous equation consists of two parts:

$$x(t) = x_h(t) + x_p(t)$$

where:
- $x_h(t)$ is the homogeneous solution 
- $x_p(t)$ is the particular solution

The general solution 2nd order linear inhomogeneous equation equals to the general solution of its homogenous part and a particular solution of its inhomogeneous part. 

##### <span style="color:rgb(0, 176, 240)">Homogeneous Solution</span>
Starting with the homogeneous equation:

$$m\ddot{x} + c\dot{x} + kx = 0$$

For free vibration $(F(t) = 0)$, we assume a solution of the form:

$$x(t) = Ae^{st}$$

This gives:

$$\dot{x}(t) = sAe^{st}$$

$$\ddot{x}(t) = s^2Ae^{st}$$

Substituting into the homogeneous equation:

$$ms^2 + cs + k = 0$$

In this way, we have ==one equation with one unknown==, instead of ==one with three== unknowns.
Substituting into the original equation:

$$m(s^2Ae^{st}) + c(sAe^{st}) + k(Ae^{st}) = 0$$

Factoring out $Ae^{st}$:

$$(ms^2 + cs + k)Ae^{st} = 0$$

Since $Ae^{st} \neq 0$, we get the characteristic equation:

$$ms^2 + cs + k = 0$$

Using the quadratic formula:

$$s_{1,2} = \frac{-c \pm \sqrt{c^2 - 4mk}}{2m}$$

We can rewrite this in terms of damping ratio $\zeta$ and natural frequency $\omega_n$:

$$s_{1,2} = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}$$

where:

$$\omega_n = \sqrt{\frac{k}{m}}$$

$$\zeta = \frac{c}{2\sqrt{mk}} = \frac{c}{2m\omega_n}$$

> [!NOTE]
> **Underdamped Case ($\zeta < 1$)**
>
> When $\zeta < 1$, the roots are complex conjugates:
>
> $$s_{1,2} = -\zeta\omega_n \pm i\omega_n\sqrt{1-\zeta^2}$$
>
> The general solution is:
>
> $$x(t) = e^{-\zeta\omega_n t}(A\cos(\omega_d t) + B\sin(\omega_d t))$$
>
> or alternatively:
>
> $$x(t) = Ce^{-\zeta\omega_n t}\cos(\omega_d t - \phi)$$
>
> where:
>- $\omega_d = \omega_n\sqrt{1-\zeta^2}$ is the damped natural frequency
>- $C = \sqrt{A^2 + B^2}$ is the amplitude
>- $\phi = \tan^{-1}(B/A)$ is the phase angle
>- $A, B$ are determined from initial conditions
>
To find the specific constants $(A, B, C, φ)$, we use initial conditions:

$$x(0) = x_0$$

$$\dot{x}(0) = v_0$$

We get:

$$A = x_0$$

$$B = \frac{v_0 + \zeta\omega_n x_0}{\omega_d}$$


> [!NOTE]
> **Critically Damped Case ($\zeta$ = 1)**
>
> When $\zeta = 1$, there is a repeated root:
>
> $$s_1 = s_2 = -\omega_n$$
>
> The general solution is:
>
> $$x(t) = (A + Bt)e^{-\omega_n t}$$
>
> where A and B are determined from initial conditions.
>
> $$A = x_0$$
>
> $$B = v_0 + \omega_n x_0$$


> [!NOTE]
> **Overdamped Case ($\zeta$> 1)**
>
> When $\zeta > 1$, there are two distinct real roots:
>
> $$s_1 = -\omega_n(\zeta + \sqrt{\zeta^2-1})$$
>
> $$s_2 = -\omega_n(\zeta - \sqrt{\zeta^2-1})$$
>
> The general solution is:
>
> $$x(t) = A_1e^{s_1t} + A_2e^{s_2t}$$
>
> Where
>
> $$A_1 = \frac{v_0 - x_0s_2}{s_1 - s_2}$$
>
> $$A_2 = \frac{v_0 - x_0s_1}{s_2 - s_1}$$



##### <span style="color:rgb(0, 176, 240)">Inhomogeneous solution</span>

For a general forcing function $F(t)$, the particular solution can be found using the variation of parameters method:

$$x_p(t) = \frac{1}{m\omega_d}\int_0^t F(\tau)e^{-\zeta\omega_n(t-\tau)}\sin[\omega_d(t-\tau)]d\tau$$

where:
- $\omega_d = \omega_n\sqrt{1-\zeta^2}$ is the damped natural frequency

For special input forcing function $F(t)$, we have:

<span style="color:rgb(112, 48, 160)">a) Step Input</span>
For a step input $F(t) = F_0u(t)$, the steady-state solution is:

$$x_p(t) = \frac{F_0}{k}$$

The complete solution including transients is:

$$x(t) = \frac{F_0}{k}\left[1 - e^{-\zeta\omega_n t}\left(\cos(\omega_d t) + \frac{\zeta}{\sqrt{1-\zeta^2}}\sin(\omega_d t)\right)\right]$$

<span style="color:rgb(112, 48, 160)">b) Harmonic Input</span>
For a harmonic input $F(t) = F_0\cos(\omega t)$, the steady-state solution is:

$$x_p(t) = X\cos(\omega t - \phi)$$

where:

$$X = \frac{F_0/k}{\sqrt{(1-\beta^2)^2 + (2\zeta \beta)^2}}$$

$$\phi = \tan^{-1}\left(\frac{2\zeta \beta}{1-\beta^2}\right)$$

$$\beta = \frac{\omega}{\omega_n}$$

<span style="color:rgb(112, 48, 160)">c) Impulse Input</span>
For an impulse input $F(t) = F_0\delta(t)$, the solution is:

$$x(t) = \frac{F_0}{m\omega_d}e^{-\zeta\omega_n t}\sin(\omega_d t)$$



<span style="color:rgb(112, 48, 160)">d) Convolution Integral</span>
For any arbitrary forcing function, the solution can be found using the convolution integral:

$$x(t) = \int_0^t h(t-\tau)F(\tau)d\tau$$

where $h(t)$ is the impulse response:

$$h(t) = \frac{1}{m\omega_d}e^{-\zeta\omega_n t}\sin(\omega_d t)$$





---
# **Transfer Function**

The transfer function is widely used in signal-processings and LTI system modeling. We transform the physical description in time-domain into a complex domain (s-domain or frequency domain)

##### <span style="color:rgb(0, 176, 240)">Time Domain to s-Domain (frequency domain)</span>

Taking the Laplace transform of the governing equation:

$$\mathcal{L}\lbrace m\ddot{x} + c\dot{x} + kx \rbrace = \mathcal{L}\lbrace f(t)\rbrace$$

$$\mathcal{L}\lbrace m\ddot{x}\rbrace + \mathcal{L}\lbrace c\dot{x}\rbrace + \mathcal{L}\lbrace kx \rbrace = \mathcal{L}\lbrace f(t)\rbrace$$

And we have the Laplace's transformations as

$$\mathcal{L}\lbrace {x}\rbrace =  X(s)$$

$$\mathcal{L}\lbrace \dot{x}\rbrace = s X(s)$$

$$\mathcal{L}\lbrace \ddot{x}\rbrace = s^2 X(s)$$

$$\mathcal{L}\lbrace f(t)\rbrace = F(s)$$

And we have

$$m s^2 X(s) + c s X(s) + k X(s) = F(s)$$

$$[m s^2  + c s  + k] X(s) = F(s)$$

$s$ is the complex number in Lapace's  s-domain.
If substituting $s=i\omega$, we shall have 

$$- \omega^2 m  X(i\omega)  + i\omega c X(i\omega) + k X(i\omega) = F(i\omega)$$

$$[- \omega^2 m    + i\omega c  + k ] X(i\omega) = F(i\omega)$$

as the Fourier transformation's production.


#####  <span style="color:rgb(0, 176, 240)">Transfer Function</span>
The transfer function $H(s)$ is:

$$H(s) = \frac{X(s)}{F(s)} = \frac{1}{ms^2 + cs + k}$$

This can be rewritten in standard form:

$$H(s) = \frac{1/m}{s^2 + 2\zeta\omega_n s + \omega_n^2}$$

If we substitute the $s=i\omega$
The transfer function $H(i\omega)$ is:

$$H(i\omega) = \frac{X(i\omega)}{F(i\omega)} = \frac{1}{-\omega^2m + i\omega c + k}$$

This can be rewritten in standard form:

$$H(i \omega) = \frac{1/m}{-\omega^2 + 2i\zeta\omega\omega_n  + \omega_n^2}$$

If we introduce  $\beta = \frac{\omega}{\omega_n}$ as the frequency ratio, we can get

$$H(i\omega) = \frac{1/k}{(1-\beta^2) + i(2\zeta \beta)}$$

##### <span style="color:rgb(0, 176, 240)">Magnitude Response</span>

$$|H(j\omega)| = \frac{1/k}{\sqrt{(1-\beta^2)^2 + (2\zeta \beta)^2}}$$

##### <span style="color:rgb(0, 176, 240)">Phase Response</span>

$$\phi(\omega) = -\tan^{-1}\left(\frac{2\zeta \beta}{1-\beta^2}\right)$$

##### <span style="color:rgb(0, 176, 240)">Resonant Frequency</span>
For underdamped systems, the resonant frequency is:

$$\omega_r = \omega_n\sqrt{1-2\zeta^2}$$

##### <span style="color:rgb(0, 176, 240)">Peak Amplitude</span>
The peak amplitude at resonance:

$$|H(i\omega_r)| = \frac{1}{2k\zeta\sqrt{1-\zeta^2}}$$



---
# **DAF in harmonic loading problem**

If the system is a static system, there is only a spring working for constraining the position change. Given a static load $f_0$, we have the static equilibrium as

$$k x = f_0$$

The static position can be found as 

$$x_0 = \frac{f_0}{k}$$

If we add a harmonic load as

$$f=f_0cos(\omega t)$$

The dynamic equilibrium goes as

$$m\ddot x + c \dot x +k x = f_0 cos(\omega t)$$

The particular solution goes as 

$$x_p = \frac{f_0/k}{\sqrt{(1-\beta^2)^2 + (2\zeta \beta)^2}} \cos(\omega t -\phi) $$

The amplitude of the harmonic solution can be noted as

$$x_a = \frac{f_0/k}{\sqrt{(1-\beta^2)^2 + (2\zeta \beta)^2}} = \frac{f_0}{k} \cdot DAF$$

Then, we have the **Dynamic Amplification factor** as 

$$DAF = \frac{1}{\sqrt{(1-\beta^2)^2 + (2\zeta \beta)^2}}$$

How the DAF changes with different damping ratios and frequency ratios are shown in the following graph. 

![|300](Figs/amp_daf.png)

The phase shift of the harmonic solution can be noted as

$$\phi = \arctan{\frac{2\zeta\beta}{1-\beta^2}}$$

![|350](Figs/phase_daf.png)

> [!NOTE]
> **Question**
>
>At $\beta =0$, why the DAF is one?

> [!NOTE]
> **Question**
>
>If $\beta <<1$, what does it mean for the dynamic system?

> [!NOTE]
> **Question**
>
>If $\beta >>1$, what does it mean for the dynamic system?

