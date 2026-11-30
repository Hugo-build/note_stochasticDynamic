

![](Figs/Example_fourierAnalysis.jpeg)




Please take the following questions before starting on this lesson.

> [!NOTE]
> **Question**
>
>- Why is frequency important?
>- Why do we need spectrum in frequencies?
>- How is the spectrum in frequencies obtained?



---
# **1. Stochastic   - from time domain to frequency domain**

![](Figs/Example_fourier.gif)
(Source: [The Fourier Transform and its Application in Machine Learning](https://medium.com/the-modern-scientist/the-fourier-transform-and-its-application-in-machine-learning-edecfac4133c))


### Fourier transformation


The Fourier Transform $F(\omega)$ of a function $f(t)$ is defined as:

$$F(\omega) = \frac{1}{2\pi}\int_{-\infty}^{\infty} f(t) e^{-i\omega t} dt$$

The inverse Fourier Transform is:

$$f(t) =  \int_{-\infty}^{\infty} F(\omega) e^{i\omega t} d\omega$$



---
# **2. Spectral Density**

The power spectrum of a time-variant stochastic process can be obtained by the Fourier transform of the auto-correlation function

$$S_{XX}(\omega) = \frac{1}{2\pi} \int_{-\infty}^{\infty} R_{XX}(\tau)e^{-i\omega \tau} d\tau$$

$S_{XX}(\omega)$ is called the spectral density of the $X(t)$ process and it is a function of angular frequency $\omega$.  
And its inverse can produce the auto-correlation functions

$$R_{XX}(\tau) = \int_{-\infty}^{\infty} S_{XX}(\omega)e^{i\omega \tau}d\omega$$

The power spectrum is a important graphical tool in statistical signal processing. In the statistical study of stochastic processes, as well as in many other branches of physics and engineering.

The power spectrum density (PSD) $S_{XX}(\omega)$ of a time variant stochastic process $X(t)$ describes the distribution of power into frequency components composing that signal. 

The power spectral density refers to the spectral energy distribution over frequency.

Summation or integration of the spectral components yields the total power (for a physical process) or variance (in a statistical process), identical to what would be obtained by integrating $X^2(t)$ over the time domain. 

**Properties**

1. The variance of a zero mean stationary process $X(t)$ equals to the area under the graph of spectral density $S_{XX}(\omega)$

$$R_{XX}(\tau=0) = \int_{-\infty}^{\infty} S_{XX}(\omega)d\omega$$

$$E[X^2] = \int^{\infty}_{-\infty} S_{XX}(\omega)d\omega$$

2. For a zero mean stochastic process, $S_{XX}(\omega)$ is the cosine transform of $R_{XX}$. $S_{XX}(\omega)$ is an even function of $\omega$. Consequently, $S_{XX}(\omega)$ is  a real quantity. 

> [!TIP]
> **Prove**
>
>$$S_{XX}(\omega) = \frac{1}{2\pi} \int_{-\infty}^{\infty} R_{XX}(\tau)e^{-i\omega \tau} d\tau$$
>
>According to Eular's equation,
>
>$$e^{iA} = \cos A + i\sin A$$
>
>$$e^{i\omega \tau} = \cos \omega \tau + i\sin \omega \tau$$
>
>We can expand the equation of the power spectrum as
>
>$$
>\begin{aligned}
>S_{XX}(\omega) &= \frac{1}{2\pi} \int_{-\infty}^{\infty} R_{XX}(\tau)e^{-i\omega \tau} d\tau \\
>&=\frac{1}{2\pi} \int_{-\infty}^{\infty} R_{XX}(\tau)(\cos \omega \tau + i\sin \omega \tau) d\tau \\
>&=\frac{1}{2\pi} (\int_{-\infty}^{\infty} R_{XX}(\tau)\cos \omega \tau d\tau +\int_{-\infty}^{\infty} R_{XX}(\tau)i\sin \omega \tau d\tau)
>\end{aligned}
>$$
>
>The auto-correlation function $R_{XX}(\tau)$ is a even function of $\tau$, and $\sin \omega \tau$ is odd over $(-\infty,\infty)$. Then, $R_{XX}(\tau)i\sin \omega \tau$ is odd over $(-\infty,\infty)$. The integration of an odd function over a symatric definition domain is zero. We have 
>
>$$\int_{-\infty}^{\infty} R_{XX}(\tau)i\sin \omega \tau d\tau = 0$$
>
>Then, we can obtain
>
>$$S_{XX}(\omega)=\frac{1}{2\pi} \int_{-\infty}^{\infty} R_{XX}(\tau)\cos \omega \tau d\tau$$
>



### Single-sided and double sided spectral density

In mathematics, the value of $\omega$ can be positive and negative [rad/s]. But in physical applications, $\omega$ represents angular frequency (or we just call frequency), which is positive valued.

In this equation,

$$S_{XX}(\omega)=\frac{1}{2\pi} \int_{-\infty}^{\infty} R_{XX}(\tau)\cos \omega \tau d\tau$$

$R_{XX}(\tau)\cos \omega \tau$ is an even function, since even function multiply even function produces an even function over a symmetric domain. For an arbitrary even function  $g(x)$.

$$\int_{-\infty}^{\infty} g(x) dx= 2\int_{0}^{\infty} g(x) dx$$

we can just integrate an even function over the positive half of the definition domain and multiply a two. And our power spectrum can be written as

$$
\begin{aligned}
S_{XX}(\omega)=&\frac{1}{2\pi} \int_{-\infty}^{\infty} R_{XX}(\tau)\cos \omega \tau d\tau\\
=&\frac{1}{\pi} \int_{0}^{\infty} R_{XX}(\tau)\cos \omega \tau d\tau
\end{aligned}
$$




---
# **3. Narrow Band & Broad Band Processes**

A narrow band process is one whose spectral occupies only a narrow band of
frequencies.

![](Figs/Example_narrowband.png)



A broad band process is one whose spectral occupies a broad band of frequencies.

![](Figs/Example_wideBand.png)






----
# **4. Differentiation of Stochastic Process**

> [!NOTE]
> **Question**
>
>If we have the displacement of a moving object (floating structure, flexible structure), noted as $\eta(t)$. And we have the auto-correlation as $R_{\eta\eta}(\tau)$, as well as its power spectrum as $S_{\eta\eta}(\tau)$. 
> 
> We further investigate into the statistical properties of the velocity $\dot{\eta}$ (or noted as $\frac{d\eta}{dt}$) and acceleration $\ddot{\eta}$ (or noted as $\frac{d^2\eta}{dt^2}$) . 

We assume $X(t)$ as a zero-mean stationary process. And we differentiate the process with respect to time $t$ to find out $\dot X(t)$ and $\ddot X(t)$. 

$$\dot X(t) = \frac{dX(t)}{dt} = \lim_{\Delta t\rightarrow 0} \frac{1}{\Delta t}[X(t+\Delta t) - X(t)]$$

*1)* $E[\dot X(t)] = 0$

$$
\begin{aligned}E[\dot X(t)] =&  E\left[ \hspace{0.28em}\hspace{0.28em}\lim_{\Delta t\rightarrow 0}\left( \frac{1}{\Delta t}[X(t+\Delta t) - X(t)] \right)\hspace{0.28em}\hspace{0.28em} \right] \\
=& \lim_{\Delta t\rightarrow 0} \frac{1}{\Delta t}E\left[ \hspace{0.28em}\hspace{0.28em} X(t+\Delta t) - X(t) \hspace{0.28em}\hspace{0.28em} \right] \\
=& \lim_{\Delta t\rightarrow 0} \frac{1}{\Delta t}(E[X(t+\Delta t)] - E[X(t)]) \\
\\
&\text{Since stationary process does not depend on absolute time,} \\
&\text{ensemble's averages at any time should be the same,} \\
&\text{we shall have } E[X(t+\Delta t)] = E[X(t)]\\
\\
=& \lim_{\Delta t\rightarrow 0} \frac{1}{\Delta t}(0) \\
=& 0
\end{aligned}
$$


*2)* $R_{X\dot{X}}, R_{\dot{X}X}$

$$
\begin{aligned}R_{X\dot{X}}(\tau) = &E[X(t) \dot X(t+\tau)] \\
=& E[X(t) \frac{dX(t+\tau)}{d \tau}] = \frac{d}{d\tau} E[ X(t) X(t+\tau)]\\
=& \frac{d}{d\tau} R_{XX}(\tau) = \dot R_{XX}(\tau)
\end{aligned}
$$

 Since $R_{YX}(\tau) = R_{XY}(-\tau)$, as introduced in [[Stochastic Process]], we can have:
 
 $$
 \begin{aligned}R_{\dot{X}X}(\tau) =& R_{X\dot{X}}(-\tau) \\
 \\
 &\text{let } \tau^\ast =\tau, \hspace{0.28em}\text{ we have } \hspace{0.28em}d\tau = - d\tau^\ast  \\
 \\
 =& R_{X\dot{X}}(\tau^\ast)\\
 \\
 & \text{follow the rule: } R_{X\dot{X}}(\tau)=\frac{d}{d\tau} R_{XX}(\tau),\\
 & \text{we use the } \tau^\ast \text{ as the input variable}\\
 \\
 =& \frac{d}{d\tau^\ast} R_{XX}(\tau^\ast)\\
 =& -\frac{d}{d\tau}E[ X(t) X(t+\tau^\ast)]\\
 =& -\frac{d}{d\tau}E[ X(t) X(t-\tau)]\\
 \\
 &\text{let } t = t^\ast+\tau\\
 \\
 =& -\frac{d}{d\tau}E[ X(t^\ast+\tau) X(t^\ast) ]\\
 =& -\frac{d}{d\tau}E[  X(t^\ast) X(t^\ast+\tau)]\\
 =& -\dot R_{XX}(\tau)
 \end{aligned}
 $$



> [!TIP]
> **Done**
>
>$$R_{X\dot{X}}(\tau) = \dot R_{XX}(\tau) = \frac{d}{d\tau} R_{XX}(\tau)$$
>
>$$R_{\dot{X}X}(\tau) = -\dot R_{XX}(\tau) = -\frac{d}{d\tau} R_{XX}(\tau)$$


The covariance between $X(t)$ and $\dot X(t)$ can be found as

$$
\begin{aligned}Cov[X(t)\dot X(t)] =& E[X(t)\dot X(t)]\\
=& E[X(t)\dot X(t+0)] \\
=& R_{X\dot{X}}(0)\\
=& \frac{d}{d\tau} R_{XX}(0)\\
&\text{Since when }\tau=0, \text{we have } R_{XX}(0) \text{ being a constant value} \\
=& 0
\end{aligned}
$$

Hence, we can say  $X(t)$ and $\dot X(t)$ are always uncorrelated.


*3)* $R_{\dot{X}\dot{X}}$

$$
\begin{aligned}R_{\dot{X}\dot{X}}(\tau) =& E[\dot X(t)\dot X(t+\tau)] \\
=& E[\dot X(t) \frac{dX(t+\tau)}{d\tau}] \\
=& \frac{d}{d\tau}E[\dot X(t)X(t+\tau)]\\
=& \frac{d}{d\tau} R_{\dot{X}X}(\tau)\\
=& \frac{d}{d\tau} [-\frac{d}{d\tau} R_{XX}(\tau)] \\
=& -\frac{d^2}{d\tau^2} R_{XX}(\tau)\\
=& -\ddot R_{XX}(\tau)
\end{aligned}
$$

> [!TIP]
> **Done**
>
> $$R_{\dot{X}\dot{X}}(\tau) = -\frac{d^2}{d\tau^2} R_{XX}(\tau) = -\ddot R_{XX}(\tau)$$


For a stationary process  $X(t)$

$$
\begin{aligned}Var[\dot X(t)] = & E[\dot X(t) \dot X(t)] - E[\dot X(t)]^2 \\
\\
&\text{We have } E[\dot X(t)] = 0\\
\\
=& E[\dot X(t) \dot X(t+0)] - 0\\
=& R_{\dot X \dot X}(0) = -\ddot R_{XX}(0)
\end{aligned}
$$

Since $Var[\dot X(t)]  > 0$, we have 

$$Var[\dot X(t)]  = -\ddot R_{XX}(0)  >0$$

and we have

$$\ddot R_{XX}(0)  <0$$

If we just treat $R_{XX}(\tau)$ as a function of $\tau$, we already have its 1st and 2nd order derivatives at $\tau=0$ :

$$\frac{d}{d\tau} R_{XX}(0) = \dot R_{XX}(0) = 0$$

$$\frac{d^2}{d\tau^2}R_{XX}(0)  =\ddot R_{XX}(0)  <0$$

Then, we shall have

> [!IMPORTANT]
> **Important**
>
>1. $R_{XX}(\tau)$ is an even function of $\tau$.
>2. If the mean of $X(t)$ is $\mu_X$, and the variance is $\sigma_X^2$, we have
>
>$$R_{XX}(0) = \mu_X^2 + \sigma_X^2 = E[X(t)^2]$$
>
>3. Since $R_{XX}(0)= E[X(t)^2]$, we have $R_{XX}(0)>0$.
>4. $R_{XX}(\tau)\leq R_{XX}(0)$ as the mathematical maximum at $\tau=0$.




*4)* $R_{X \ddot X}$, $R_{\ddot X X}$

$$
\begin{aligned}R_{X \ddot X}(\tau)  =& E[X(t)\ddot X(t+\tau)] \\
=& E[ X(t) \frac{d^2X(t+\tau)}{d\tau^2}] \\
=& \frac{d^2}{d\tau^2}E[ X(t)X(t+\tau)]\\
=& \frac{d^2}{d\tau^2} R_{XX}(\tau)\\
=& \ddot R_{XX}(\tau)
\end{aligned}
$$

> [!TIP]
> **Done**
>
> $$R_{X \ddot X}  = \frac{d^2}{d\tau^2} R_{XX}(\tau)$$


$$
\begin{aligned}R_{\ddot X X}(\tau)
=& R_{ X \ddot X}(-\tau) \\
\\
&\text{let } \tau^\ast =-\tau \\
\\
=& R_{X\ddot{X}}(\tau^\ast)\\
\\
& \text{follow the rule: } R_{X\ddot{X}}(\tau)=\frac{d^2}{d\tau^2} R_{XX}(\tau),\\
& \text{we use the } \tau^\ast \text{ as the input variable}\\
\\
=& \frac{d^2}{d\tau^{\ast2}} R_{XX}(\tau^\ast)\\
=& \frac{d^2}{d\tau^{\ast2}} E[ X(t)X(t+\tau^\ast)]\\
\\
&\text{if } \tau^\ast = -\tau, \hspace{0.28em}\text{ we have } \hspace{0.28em}d\tau = - d\tau^\ast ,\hspace{0.28em} d\tau^2 = d\tau^{\ast2} \\
\\
=& \frac{d^2}{d\tau^{2}}E[ X(t)X(t-\tau)]\\
\\
&\text{let } t = t^\ast+\tau\\
\\
=& \frac{d^2}{d\tau^{2}}E[ X(t^\ast+\tau) X(t^\ast) ]\\
=& \frac{d^2}{d\tau^{2}}E[  X(t^\ast) X(t^\ast+\tau)]\\
=& \frac{d^2}{d\tau^{2}}R_{XX}(\tau)
\end{aligned}
$$

> [!TIP]
> **Done**
>
> $$R_{\ddot X X }  = \frac{d^2}{d\tau^2} R_{XX}(\tau) = R_{X \ddot X }$$




*5)* $R_{\ddot{X}\ddot{X}}$

$$
\begin{aligned}R_{\ddot{X}\ddot{X}}(\tau) =& E[\ddot X(t)\ddot X(t+\tau)] \\
=& E[\ddot X(t) \frac{d^2X(t+\tau)}{d\tau^2}] \\
=& \frac{d^2}{d\tau^2}E[\ddot X(t)X(t+\tau)]\\
=& \frac{d^2}{d\tau^2} R_{\ddot{X}X}(\tau)\\
=& \frac{d^2}{d\tau^2} (\frac{d^2}{d\tau^{2}}R_{XX}(\tau))\\
=& \frac{d^4}{d\tau^4} R_{XX}(\tau)\\
\end{aligned}
$$

> [!TIP]
> **Done**
>
> $$R_{\ddot{X}\ddot{X}}(\tau) = \frac{d^4}{d\tau^4} R_{XX}(\tau)$$







---
# **5. Spectral Density for a Derived Process**

We still assume $X(t)$ as a stationary process ( stationary stochastic process ).

> [!NOTE]
> **Question**
>
> If the Spectral density $S_{XX}(\omega)$ is known, how do you find the spectral density function $S_{\dot X \dot X}$ as well as $S_{\ddot X \ddot X}$ ?


*1)* $S_{X\dot X}(\omega)$, $S_{\dot X X}(\omega)$

We have 

$$R_{XX}(\tau) = \int_{-\infty}^{\infty} S_{XX}(\omega)e^{i\omega \tau}d\omega$$

as the Fourier transformation of $S_{XX}(\omega)$, if we take the derivative of the auto-correlation function $R_{XX}(\tau)$, we shall have:

$$
\begin{aligned}\frac{d}{d\tau}R_{XX}(\tau)
=& \frac{d}{d\tau}\int_{-\infty}^{\infty} S_{XX}(\omega)e^{i\omega \tau}d\omega \\
=& \int_{-\infty}^{\infty} S_{XX}(\omega) (\frac{d}{d\tau}e^{i\omega \tau}) d\omega \\
=& \int_{-\infty}^{\infty} S_{XX}(\omega) (i\omega) e^{i\omega \tau} d\omega \\
=& \int_{-\infty}^{\infty} i\omega \hspace{0.28em}S_{XX}(\omega)  e^{i\omega \tau} d\omega
\end{aligned}
$$

Since 

$$
\begin{aligned}\frac{d}{d\tau}R_{XX}(\tau)
=& R_{X\dot{X}}(\tau)\\
& \text{we take Fourier transformation to } R_{X\dot{X}}(\tau)\\
=& \int_{-\infty}^{\infty} S_{X\dot X}(\omega)e^{i\omega \tau}d\omega
\end{aligned}
$$

Based on the two equilibriums above, we can have:

$$\int_{-\infty}^{\infty} i\omega \hspace{0.28em}S_{XX}(\omega)  e^{i\omega \tau} d\omega = \int_{-\infty}^{\infty} S_{X\dot X}(\omega)e^{i\omega \tau}d\omega$$

And we have
> [!TIP]
> **Done**
>
> $$ S_{X\dot X}(\omega) = i\omega \hspace{0.28em}S_{XX}(\omega) $$

Since 

$$
\begin{aligned}\frac{d}{d\tau}R_{XX}(\tau)
=& R_{X\dot{X}}(\tau) = -R_{\dot{X}X}(\tau)\\
& \text{we take Fourier transformation to } R_{\dot{X}X}(\tau)\\
=& -\int_{-\infty}^{\infty} S_{\dot X X}(\omega)e^{i\omega \tau}d\omega
\end{aligned}
$$

And we can get 

$$\int_{-\infty}^{\infty} -S_{\dot X X}(\omega)e^{i\omega \tau}d\omega = \int_{-\infty}^{\infty} i\omega \hspace{0.28em}S_{XX}(\omega)  e^{i\omega \tau} d\omega $$

> [!TIP]
> **Done**
>
> $$S_{\dot X X}(\omega)= - i\omega \hspace{0.28em}S_{XX}(\omega)  $$




*2)* $S_{\dot X \dot X}(\omega)$

We take the 2nd order derivative of the auto-correlation function $R_{XX}(\tau)$, we shall have:

$$
\begin{aligned}\frac{d^2}{d\tau^2}R_{XX}(\tau)
=& \frac{d^2}{d\tau^2}\int_{-\infty}^{\infty} S_{XX}(\omega)e^{i\omega \tau}d\omega \\
=& \int_{-\infty}^{\infty} S_{XX}(\omega) (\frac{d^2}{d\tau^2}e^{i\omega \tau}) d\omega \\
=& \int_{-\infty}^{\infty} S_{XX}(\omega) (-\omega^2) e^{i\omega \tau} d\omega \\
=& \int_{-\infty}^{\infty} -\omega^2 \hspace{0.28em}S_{XX}(\omega)  e^{i\omega \tau} d\omega \\
=& -\int_{-\infty}^{\infty} \omega^2 \hspace{0.28em}S_{XX}(\omega)  e^{i\omega \tau} d\omega
\end{aligned}
$$

Since 

$$
\begin{aligned}\frac{d^2}{d\tau^2}R_{XX}(\tau)
=& -R_{\dot X \dot X}(\tau)\\
& \text{we take Fourier transformation to } R_{\dot X\dot{X}}(\tau)\\
=& -\int_{-\infty}^{\infty} S_{\dot X\dot X}(\omega)e^{i\omega \tau}d\omega\\
\end{aligned}
$$

We can further obtain:

$$-\int_{-\infty}^{\infty} \omega^2 \hspace{0.28em}S_{XX}(\omega)  e^{i\omega \tau} d\omega  = -\int_{-\infty}^{\infty} S_{\dot X\dot X}(\omega)e^{i\omega \tau}d\omega$$

And then, 

$$\omega^2 \hspace{0.28em}S_{XX}(\omega) = S_{\dot X\dot X}(\omega)$$

> [!TIP]
> **Done**
>
>$$S_{\dot X\dot X}(\omega) = \omega^2 \hspace{0.28em}S_{XX}(\omega)$$





*3)* $S_{\ddot X \ddot X}(\omega)$

We take the 4th order derivative of the auto-correlation function $R_{XX}(\tau)$, we shall have:

$$
\begin{aligned}\frac{d^4}{d\tau^4}R_{XX}(\tau)
=& \frac{d^4}{d\tau^4}\int_{-\infty}^{\infty} S_{XX}(\omega)e^{i\omega \tau}d\omega \\
=& \int_{-\infty}^{\infty} S_{XX}(\omega) (\frac{d^4}{d\tau^4}e^{i\omega \tau}) d\omega \\
=& \int_{-\infty}^{\infty} S_{XX}(\omega) (\omega^4) e^{i\omega \tau} d\omega \\
=& \int_{-\infty}^{\infty} \omega^4 \hspace{0.28em}S_{XX}(\omega)  e^{i\omega \tau} d\omega
\end{aligned}
$$

Since 

$$
\begin{aligned}\frac{d^4}{d\tau^4}R_{XX}(\tau)
=& R_{\ddot X \ddot X}(\tau)\\
& \text{we take Fourier transformation to } R_{\ddot X\ddot{X}}(\tau)\\
=& \int_{-\infty}^{\infty} S_{\ddot X\ddot X}(\omega)e^{i\omega \tau}d\omega\\
\end{aligned}
$$

We can further obtain:

$$\int_{-\infty}^{\infty} \omega^4 \hspace{0.28em}S_{XX}(\omega)  e^{i\omega \tau} d\omega  = \int_{-\infty}^{\infty} S_{\ddot X\ddot X}(\omega)e^{i\omega \tau}d\omega$$

And then, 

$$\omega^4 \hspace{0.28em}S_{XX}(\omega) = S_{\ddot X\ddot X}(\omega)$$

> [!TIP]
> **Done**
>
>$$S_{\ddot X\ddot X}(\omega) = \omega^4 \hspace{0.28em}S_{XX}(\omega)$$




---
# **6. Spectral Moments**


Similar to the way of formulating the moments for a PDF function,

$$\mu_X^{(n)} = \int_{-\infty}^{\infty} x^n f_X(x) dx$$

we can establish moments for the spectral density function as

$$m_{XX}^{(n)} = \int_{-\infty}^{\infty} \omega^n S_{XX}(\omega) d\omega$$

> [!IMPORTANT]
> **Important**
>
>we can have:
>1) For the zero order spectral moment,
>
>$$
>\begin{aligned}m_{XX}^{(0)} =& \int_{-\infty}^{\infty} \omega^0 S_{XX}(\omega)d\omega \\
>=& \int_{-\infty}^{\infty} \omega^0 S_{XX}(\omega)e^{i\omega 0}d\omega\\
>=& \int_{-\infty}^{\infty} S_{XX}(\omega)e^{i\omega 0}d\omega\\
>=& R_{XX}(0)\\
>=& E[X(t)X(t+0)] = E[X(t)^2]\\
>=&Var[X(t)] + E[X(t)]^2\\
>\\
>& \text{for a zero mean stationary process } X(t)\\
>\\
>=&Var[X(t)]
>\end{aligned}
>$$
>
>2) For the 2nd order spectral moment,
>
>$$
>\begin{aligned}m_{XX}^{(2)} =& \int_{-\infty}^{\infty} \omega^2 S_{XX}(\omega)d\omega \\
>=& \int_{-\infty}^{\infty} \omega^2 S_{XX}(\omega)e^{i\omega 0}d\omega\\
>=& \omega^2\int_{-\infty}^{\infty} S_{XX}(\omega)e^{i\omega 0}d\omega\\
>=& R_{\dot X \dot X}(0)\\
>=& E[\dot X(t) \dot X(t+0)] = E[\dot X(t)^2]\\
>=&Var[\dot X(t)] + E[\dot X(t)]^2\\
>\\
>& \text{for a zero mean stationary process } X(t)\\
>\\
>=&Var[\dot X(t)]
>\end{aligned}
>$$
>
>3) For the 4th order spectral moment,
>
>$$
>\begin{aligned}m_{XX}^{(4)} =& \int_{-\infty}^{\infty} \omega^4 S_{XX}(\omega)d\omega \\
>=& \int_{-\infty}^{\infty} \omega^4 S_{XX}(\omega)e^{i\omega 0}d\omega\\
>=& \omega^4\int_{-\infty}^{\infty} S_{XX}(\omega)e^{i\omega 0}d\omega\\
>=& R_{\ddot X \ddot X}(0)\\
>=& E[\ddot X(t) \ddot X(t+0)] = E[\ddot X(t)^2]\\
>=&Var[\ddot X(t)] + E[\ddot X(t)]^2\\
>\\
>& \text{for a zero mean stationary process } X(t)\\
>\\
>=&Var[\ddot X(t)]
>\end{aligned}
>$$



