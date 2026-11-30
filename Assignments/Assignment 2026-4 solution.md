

---
# **Problem 1: Statistical Inference**

### A)
A sample of a variable X is assumed to follow an exponential distribution:

$$F_X(x) = 1-exp\lbrace-\frac{x}{\lambda}\rbrace; \hspace{0.28em}\hspace{0.28em} x\geq0$$

The parameter, $\lambda$, can be estimated by $\bar{x}$, which is the sample mean of a sample with size $N = 20$. The customer has required that the standard deviation of the estimate for $\lambda$ should be less than $2.5$% of the mean. 

> [!TIP]
> **Hint**
>
>For an exponential distribution
>
>$$F_X(x) = 1-exp\lbrace-\frac{x}{\lambda}\rbrace; \hspace{0.28em}\hspace{0.28em} x\geq0$$
>
> $$E[X] = \lambda$$
>
> $$Var[X] = \lambda^2$$
>
> ---
> For independent variables: 
>
> $$Var[aX+bY] = a^2Var[X] + b^2Var[Y]$$

###### *A1)*
> [!NOTE]
> **Question**
>
Is the actual sample size of 20 large enough to fulfill the customer's requirement? What would you recommend?

> [!TIP]
> **Solution**
>
>The estimate for $\lambda$ 
>
>$$\hat{\lambda} = \frac{1}{N}\sum_{i=1}^{N}x_i$$
>
>The variance of $\lambda$ can be obtained by
>
>$$
>\begin{aligned}Var[\lambda] = &Var[\frac{1}{N}\sum_{i=1}^{N}x_i] \\
>=&\frac{1}{N^2}\sum_{i=1}^{N}Var[x_i]
>\\
>=&\frac{1}{N^2}\sum_{i=1}^{N}\hat\lambda^2\\
>=&\frac{1}{N^2}N\hat\lambda^2\\
>=&\frac{\hat\lambda^2}{N}
>\end{aligned}
>$$
>
>If $N=20$, the standard deviation is calculated as
>
>$$\sigma = \sqrt{Var[\lambda]} =\frac{\hat\lambda}{\sqrt{N}} = 0.2236\hat\lambda$$
>
>And we know that the $\lambda$ is estimated by the sample mean $\bar{x}$.
>Now, we have $\sigma = 0.2236\hat\lambda = 22.36$% $\bar{x}$. This does not satisfy the requirement from the client. 
>---
>If the standard deviation of the estimate for $\lambda$ should be less than $2.5$% of the mean.
>
>$$\sigma=\frac{\hat\lambda}{\sqrt{N}}\leq 0.025 \bar{x} = 0.025\hat\lambda$$
>
>$$\frac{\hat\lambda}{\sqrt{N}}\leq 0.025\hat\lambda$$
>
>We have $N\geq1600$ with such a requirement. 


### B)
We have collected 20 observations for the annual maximum significant wave height given below:
{11.9, 8.9, 9.4, 12.2, 11.5, 11.5, 12.8, 10.5, 14.5, 10.7, 11.5, 13, 9.4, 12.1, 9, 9.5, 12.3, 9.9, 9.4, 8.8} [m]

###### *B1)*
> [!NOTE]
> **Question**
>
Select a proper probabilistic model. Indicate adequacy of your choice by plotting data in a proper probability paper. (Hint: choose from Weibull and Gumbel distributions)

> [!TIP]
> **Solution**
>
>**Step 1: Find probability paper:**
>*For the Gumbel distribution, the probability paper can be found as:*
>The CDF function of a Gumbel distribution is noted as
>
>$$F_X(x) = exp\lbrace-exp\lbrace-(\frac{x-\alpha}{\beta})\rbrace\rbrace$$
>
>We logarithmize both sides, we get:
>
>$$-log(F_X(x)) = exp\lbrace-(\frac{x-\alpha}{\beta})$$
>
>We logarithmize both sides one more time, we get:
>
>$$-log(-log(F_X(x))) = \frac{x-\alpha}{\beta}$$
>
>We let $-log(-log(F_X(x)))=y$, $k=1/\beta$ and $b=-\alpha/\beta$, we can get a form of
>
>$$y = kx+b$$
>
>*For a 2-parameter Weibull distribution -> probability paper:*
> The CDF function of a 2-parameter Weibull distribution is noted as
>
> $$F_X(x) = 1-exp\lbrace -(\frac{x}{\alpha})^\beta \rbrace \hspace{0.28em} ; x\geq 0$$
>
> We re-arrange this equation as
>
> $$exp\lbrace -(\frac{x}{\alpha})^\beta \rbrace = 1-F_X(x) $$
>
> To get a linear function, we logarithmize the equation at both sides
>
> $$(\frac{x}{\alpha})^\beta  = -ln(1-F_X(x)) $$
>
> We further logarithmize the equation
>
> $$\beta\hspace{0.28em} ln(\frac{x}{\alpha}) = ln(-ln(1-F_X(x))) $$
>
> $$\beta ln(x) - \beta ln(\alpha) = ln(-ln(1-F_X(x))) $$
> 
> We let $ln(-ln(1-F_X(x)))=y$, $k=\beta$ and $b=-\beta ln(\alpha)$, we can get
>a form of
>
>$$y = kx+b$$
>
>---
>**Step 2: Treat samples with probability paper:**
>When we are fitting data with a probability model, if one model fits well, the data should get as close as possible to the straight line in the probability paper. 
>
>We first sort the data into
> {8.8, 8.9, 9.0, 9.4, 9.4, 9.5, 9.9, 10.5, 10.7, 11.5, 11.5, 11.5, 11.9, 12.1, 12.2, 12.3, 12.8, 13.0, 14.5}
> 
> And the we find out the cumulative frequency of each values

The cumulative frequency is calculated as follows.

| x                                                                                                                              | cumulative <br>frequency                                                                                                                                |
| ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 8.80<br>8.9<br>9<br>9.4<br>9.50<br>9.90<br>10.50<br>10.70<br>11.50<br>11.90<br>12.10<br>12.20<br>12.30<br>12.80<br>13<br>14.50 | 0.0500<br>0.1000<br>0.1500<br>0.3000<br>0.3500<br>0.4000<br>0.4500<br>0.5000<br>0.6500<br>0.7000<br>0.7500<br>0.8000<br>0.8500<br>0.9000<br>0.9500<br>1 |

We can have the plots as follows.
![|450](figs/Ex2_B1_probpaper.png)

**In this case, Gumbel distribution looks better for those small values.**


*B2)*
> [!NOTE]
> **Question**
>
Estimate the parameters of the chosen probabilistic model using method of moments. Show fitted model together with the empirical distribution from the data.

Expected value: $E[X] = \alpha+0.5722 \beta$
Standard deviation: $STD[X] =1.28255\beta$

> [!TIP]
> **Solution**
>
>For the distribution function:
>
>$$E[H] = \alpha+0.5722 \beta$$
>
>$$\sigma_H = \sqrt{Var[H]} = 1.28255\beta$$
>
>For the samples:
>
>$$\bar{h} = \frac{1}{m}\sum_{i=1}^{m}h_i = \frac{218.80}{20} = 10.34$$
>
>$$s_H = \sqrt{\frac{1}{m-1}\sum_{i=1}^{m}(h_i-\bar h)^2} = \sqrt{\frac{50.05}{20-1}} = \sqrt{2.6} = 1.62$$
>
>Since wee use moment estimator to estimate parameters $\alpha,\beta$. We note the estimates as $\hat\alpha,\hat\beta$. 
>
>And we let sample mean to be equal to the expectancy of the distribution, and the sample standard deviation to be the standard deviation of the distributions. 
>we have:
>
>$$E[H] = \bar{h}$$
>
>$$\sigma_H = s_H$$
>
>And we can establish two equations for solving:
>
>$$\hat\alpha+0.5722 \hat\beta = 10.34$$
>
>$$1.28255\hat\beta = 1.62$$
>
>After solving these two equations with two unknowns, we can obtain:
>
>$$\alpha = 10.2096$$
>
>$$\beta = 1.2654$$
> 



---
# **Problem 2 - Auto correlation

Suppose that $X(t)$ is a zero-mean stationary stochastic process with autocorrelation function: $𝑅_{XX}(𝜏) = 𝑅(𝜏)$. 

### (A1) (**optional**)

Can you prove that 
> [!NOTE]
> **Question**
>
>$$R_{X\dot{X}}(\tau) = \frac{d}{d\tau} R(\tau)$$
>
>$$R_{\dot X\dot{X}}(\tau) = -\frac{d^2}{d\tau^2} R(\tau)$$
>
>$$R_{X\ddot{X}}(\tau) = \frac{d^2}{d\tau^2} R(\tau)$$
>
>$$R_{\dot X \ddot{X}}(\tau) = -\frac{d^3}{d\tau} R(\tau^3)$$

> [!TIP]
> **Solution**
>
>$$
>\begin{aligned}R_{X\dot{X}}(\tau) = &E[X(t) \dot X(t+\tau)] \\
>=& E[X(t) \frac{dX(t+\tau)}{d \tau}] = \frac{d}{d\tau} E[ X(t) X(t+\tau)]\\
>=& \frac{d}{d\tau} R(\tau)
>\end{aligned}
>$$

> [!TIP]
> **Solution**
>
>$$
>\begin{aligned}R_{\dot{X}\dot{X}}(\tau) =& E[\dot X(t)\dot X(t+\tau)] \\
>=& E[\dot X(t) \frac{dX(t+\tau)}{d\tau}] \\
>=& \frac{d}{d\tau}E[\dot X(t)X(t+\tau)]\\
>=& \frac{d}{d\tau} R_{\dot{X}X}(\tau)\\
>=& \frac{d}{d\tau} [-\frac{d}{d\tau} R_{XX}(\tau)] \\
>=& -\frac{d^2}{d\tau^2} R(\tau)
>\end{aligned}
>$$
>

> [!TIP]
> **Solution**
>
>$$
>\begin{aligned}R_{X \ddot X}(\tau)  =& E[X(t)\ddot X(t+\tau)] \\
>=& E[ X(t) \frac{d^2X(t+\tau)}{d\tau^2}] \\
>=& \frac{d^2}{d\tau^2}E[ X(t)X(t+\tau)]\\
>=& \frac{d^2}{d\tau^2} R(\tau)
>\end{aligned}
>$$

> [!TIP]
> **Solution**
>
>$$
>\begin{aligned}R_{\dot X \ddot X}(\tau)  =& E[\dot X(t)\ddot X(t+\tau)] \\
>=& E[ \dot X(t) \frac{d^2X(t+\tau)}{d\tau^2}] \\
>=& \frac{d^2}{d\tau^2}E[ \dot X(t)X(t+\tau)]\\
>=&  \frac{d^2}{d\tau^2}[-\frac{d}{d\tau} R_{XX}(\tau)]\\
>=& -\frac{d^3}{d\tau^3} R(\tau)\\
>\end{aligned}
>$$


### (A2)
> [!NOTE]
> **Question**
>
Suppose now $R(\tau)$ is given $R(\tau)=\cos(\omega \tau)$, where $\omega$ is known. 

Please find the correlation coefficients between:
- $X(t)$ and $\dot X(t)$
- $X(t)$ and $\ddot X(t)$
- $\dot X(t)$ and $\ddot X(t)$

And please comment on the results.


> [!TIP]
> **Solution**
>
>$$\sigma_X^2 = R_{XX}(\tau=0) = \cos(0)$$
>
>$$\sigma_{\dot X}^2 = R_{\dot X \dot X}(\tau=0) =  -\frac{d^2 R(\tau)}{d\tau^2}|_{\tau=0} = \omega^2$$
>
>$$\sigma_{\ddot X}^2 = R_{\ddot X \ddot X}(\tau=0) =  -\frac{d^4 R(\tau)}{d\tau^4}|_{\tau=0} = \omega^4$$
>
>The correlation coefficient is generally given by:
>
>$$\rho(X,Y) = \frac{COV[XY]}{\lbrace Var[X]Var[Y]\rbrace^{\frac{1}{2}}}$$
>
>And we can have:
>
>$$\rho(X(t)\dot X(t)) = \frac{COV[X(t) \dot X(t)]}{\sigma_X \sigma_{\dot X}} = \frac{1}{\omega} \frac{d}{d\tau} R(\tau) = \frac{1}{\omega} (-\omega) \sin(\omega \cdot 0) = 0$$
>
>$$\rho(X(t)\ddot X(t)) = \frac{COV[X(t) \ddot X(t)]}{\sigma_X \sigma_{\ddot X}} = \frac{1}{\omega^2} \frac{d}{d\tau} R(\tau) = \frac{1}{\omega^2} (-\omega^2) \cos(\omega \cdot 0) = -1$$
>
>$$\rho(\dot X(t)\ddot X(t)) = \frac{COV[\dot X(t) \ddot X(t)]}{ \sigma_{\dot X} \sigma_{\ddot X}} = \frac{1}{\omega^3} \left(-\frac{d^3}{d\tau^3} R(\tau)\right) = \frac{1}{\omega^3} (-\omega^3) \sin(\omega \cdot 0) = 0$$
>



---
# **Problem 3 - Spectrum vs. auto-correlation**


$X(t)$ is a zero-mean stationary stochastic process with spectral density function:

$$S_{XX} = \frac{A}{\Omega} \exp{(-\frac{\omega^2}{4\Omega^2})}$$

### (A1) 
> [!NOTE]
> **Question**
>
> Determine the spectral density function for $\dot{X}(t)$, $S_{\dot X \dot X}(\omega)$ and  $\ddot{X}(t)$, $S_{\ddot X \ddot X}(\omega)$. 


> [!TIP]
> **Tip**
>
>$$S_{XX} = \frac{1}{2\pi}\int_{-\infty}^{\infty} R_{XX}(\tau)e^{-i\omega \tau} d\tau$$
>
>$$R_{XX} = \int_{-\infty}^{\infty} S_{XX}(\tau)e^{i\omega \tau} d\tau$$
>
>We take the 2nd order derivative of the auto-correlation function $R_{XX}(\tau)$, we shall have:
>
>$$
>\begin{aligned}\frac{d^2}{d\tau^2}R_{XX}(\tau)
>=& \frac{d^2}{d\tau^2}\int_{-\infty}^{\infty} S_{XX}(\omega)e^{i\omega \tau}d\omega \\
>=& \int_{-\infty}^{\infty} S_{XX}(\omega) (\frac{d^2}{d\tau^2}e^{i\omega \tau}) d\omega \\
>=& \int_{-\infty}^{\infty} S_{XX}(\omega) (-\omega^2) e^{i\omega \tau} d\omega \\
>=& \int_{-\infty}^{\infty} -\omega^2 \hspace{0.28em}S_{XX}(\omega)  e^{i\omega \tau} d\omega \\
>=& -\int_{-\infty}^{\infty} \omega^2 \hspace{0.28em}S_{XX}(\omega)  e^{i\omega \tau} d\omega
>\end{aligned}
>$$
>
>Since 
>
>$$
>\begin{aligned}\frac{d^2}{d\tau^2}R_{XX}(\tau)
>=& -R_{\dot X \dot X}(\tau)\\
>& \text{we take Fourier transformation to } R_{\dot X\dot{X}}(\tau)\\
>=& -\int_{-\infty}^{\infty} S_{\dot X\dot X}(\omega)e^{i\omega \tau}d\omega\\
>\end{aligned}
>$$
>
>We can further obtain:
>
>$$-\int_{-\infty}^{\infty} \omega^2 \hspace{0.28em}S_{XX}(\omega)  e^{i\omega \tau} d\omega  = -\int_{-\infty}^{\infty} S_{\dot X\dot X}(\omega)e^{i\omega \tau}d\omega$$
>
>And then, 
>
>$$\omega^2 \hspace{0.28em}S_{XX}(\omega) = S_{\dot X\dot X}(\omega)$$
>
>---
>We take the 4th order derivative of the auto-correlation function $R_{XX}(\tau)$, we shall have:
>
>$$
>\begin{aligned}\frac{d^4}{d\tau^4}R_{XX}(\tau)
>=& \frac{d^4}{d\tau^4}\int_{-\infty}^{\infty} S_{XX}(\omega)e^{i\omega \tau}d\omega \\
>=& \int_{-\infty}^{\infty} S_{XX}(\omega) (\frac{d^4}{d\tau^4}e^{i\omega \tau}) d\omega \\
>=& \int_{-\infty}^{\infty} S_{XX}(\omega) (\omega^4) e^{i\omega \tau} d\omega \\
>=& \int_{-\infty}^{\infty} \omega^4 \hspace{0.28em}S_{XX}(\omega)  e^{i\omega \tau} d\omega
>\end{aligned}
>$$
>
>Since 
>
>$$
>\begin{aligned}\frac{d^4}{d\tau^4}R_{XX}(\tau)
>=& R_{\ddot X \ddot X}(\tau)\\
>& \text{we take Fourier transformation to } R_{\ddot X\ddot{X}}(\tau)\\
>=& \int_{-\infty}^{\infty} S_{\ddot X\ddot X}(\omega)e^{i\omega \tau}d\omega\\
>\end{aligned}
>$$
>
>We can further obtain:
>
>$$\int_{-\infty}^{\infty} \omega^4 \hspace{0.28em}S_{XX}(\omega)  e^{i\omega \tau} d\omega  = \int_{-\infty}^{\infty} S_{\ddot X\ddot X}(\omega)e^{i\omega \tau}d\omega$$
>
>And then, 
>
>$$\omega^4 \hspace{0.28em}S_{XX}(\omega) = S_{\ddot X\ddot X}(\omega)$$


According to the tips, we can get the solution.
> [!TIP]
> **Solution**
>
>Since
>
>$$S_{\dot X\dot X}(\omega) = \omega^2 \hspace{0.28em}S_{XX}(\omega)$$
>
>we get:
>
>$$S_{\dot X\dot X}(\omega) = \omega^2 \hspace{0.28em}\frac{A}{\Omega} \exp{(-\frac{\omega^2}{4\Omega^2})}$$
>
>---
>Since
>
>$$S_{\ddot X\ddot X}(\omega) = \omega^4 \hspace{0.28em}S_{XX}(\omega)$$
>
>we get:
>
>$$S_{\ddot X\ddot X}(\omega) = \omega^4 \hspace{0.28em}\frac{A}{\Omega} \exp{(-\frac{\omega^2}{4\Omega^2})}$$




### (A2)
> [!NOTE]
> **Question**
>
> Determine the auto-correlation function for $𝑋(𝑡)$: $𝑅_{XX}(𝜏)$.

> [!TIP]
> **Hint**
>
>$$\int_{0}^{\infty} e^{-at^2} dt = \frac{1}{2}\sqrt{\frac{\pi}{a}} e^{-x^2/a}$$


> [!TIP]
> **Solution**
>
>We have $R_{XX}(\tau)$ as the reversed Fourier transformation of $S_{XX}(\omega)$
>
>$$R_{XX}(\tau) =\int_{-\infty}^{\infty} S_{XX}(\omega)e^{i\omega \tau} d\omega$$
>
>where the $e^{i\omega \tau}$ can be expanded as Eular's equation tells
>
>$$e^{i\omega \tau} = \cos (\omega \tau) + i \sin (\omega \tau)$$
>
>We can expand the equation of the power spectrum as
>
>$$
>\begin{aligned}
>R_{XX}(\omega) &= \frac{1}{2\pi} \int_{-\infty}^{\infty} S_{XX}(\tau)e^{i\omega \tau} d\tau \\
>&= \int_{-\infty}^{\infty} S_{XX}(\tau)(\cos \omega \tau + i\sin \omega \tau) d\tau \\
>&=\int_{-\infty}^{\infty} S_{XX}(\tau)\cos \omega \tau d\tau +\int_{-\infty}^{\infty} S_{XX}(\tau)i\sin \omega \tau d\tau
>\end{aligned}
>$$
>
>The auto-correlation function $R_{XX}(\tau)$ is a even function of $\tau$, and $\sin \omega \tau$ is odd over $(-\infty,\infty)$. Then, $R_{XX}(\tau)i\sin \omega \tau$ is odd over $(-\infty,\infty)$. The integration of an odd function over a symatric definition domain is zero. We have 
>
>$$\int_{-\infty}^{\infty} S_{XX}(\tau)i\sin \omega \tau d\tau = 0$$
>
>Then, we can obtain
>
>$$R_{XX}(\omega)=\int_{-\infty}^{\infty} S_{XX}(\tau)\cos \omega \tau d\tau$$
>
>And then,
>
>$$
>\begin{aligned}R_{XX}(\omega)
>=&\int_{-\infty}^{\infty} S_{XX}(\tau)\cos \omega \tau d\tau \\
>=&\int_{-\infty}^{\infty} \frac{A}{\Omega} \exp{(-\frac{\omega^2}{4\Omega^2})} \cos \omega \tau d\tau\end{aligned}
>$$
>
>Since we have the hint:
>
>$$\int_{0}^{\infty} e^{-at^2} dt = \frac{1}{2}\sqrt{\frac{\pi}{a}} e^{-x^2/a}$$
>
>And in our case:
>- $\tau = 2x$
>- $a = \frac{1}{4\Omega^2}$
>- $t^2 = \omega^2$
>
>And we can get:
>
>$$
>\begin{aligned}R_{XX}(\omega)
>=&\int_{-\infty}^{\infty} \frac{A}{\Omega} \exp{(-\frac{\omega^2}{4\Omega^2})} \cos \omega \tau d\tau\ \\
>=&2A\sqrt{\pi}e^{-\tau^2 \Omega^2} \end{aligned}
>$$
>



### (A3)
A heave compensator is applied to compensate for the vertical motion of a platform because of the equipment. To control the system, it is important to predict the wave elevation after the present situation.

It is required that the correlation coefficient between the wave elevation at 𝑡 + Δ𝑡 and the wave elevation at 𝑡 should be larger than $0.95$:  

$$\rho_{X(t)X(t+\Delta t)} > 0.95$$

This requirement is to ensure a good prediction of the elevation at time 𝑡 + Δ𝑡 from $X(t)$.  

> [!NOTE]
> **Question**
>
> Based on the information and the results from (A2), determine the critical value of Δ𝑡 when Ω is given to fulfill the requirements.

> [!TIP]
> **Solution**
>
>For a zero-mean process, we have
>
>$$
>\begin{aligned} \rho = &\frac{Cov[X(t)X(t+\Delta t)]}{\sigma_X \sigma_X}\\
>=& \frac{E[(X(t)-E[X])(X(t+\Delta t)-E[X(t+\Delta t)])]}{\sigma_X \sigma_X} = \frac{E[X(t)X(t+\Delta t)]}{R_{XX}(0)}\\
>=& \frac{R_{XX}(\Delta t)}{R_{XX}(0)} \\
>=& \frac{2A\sqrt{\pi}e^{-\tau^2 \Omega^2}}{2A\sqrt{\pi}} = e^{-(\Omega \Delta t)^2}\\
>\end{aligned}
>$$
>
>If $\rho_{X(t)X(t+\Delta t)} > 0.95$,
>
>$$\Delta t < 0.23/\Omega$$
>
>$\Delta t$ decreases with increasing $\Omega$. The possibility to predict what happens after the present situation becomes less when the value of $\Omega$ is increasing.
>
>From the expression for the spectral density $𝑆_{XX}(𝜔)$ it is seen that the process becomes more broad-banded when $\Omega$ is increasing. 
>
>If $\Omega$ goes to positive infinite, we get white noise and all values of $\Omega$ are presented in the spectrum. For the white noise process the correlation is zero for all Δ𝑡 > 0 and we have no possibility to predict what will happen.



