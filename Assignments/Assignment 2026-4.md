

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


### B)
We have collected 20 observations for the annual maximum significant wave height given below:
{11.9, 8.9, 9.4, 12.2, 11.5, 11.5, 12.8, 10.5, 14.5, 10.7, 11.5, 13, 9.4, 12.1, 9, 9.5, 12.3, 9.9, 9.4, 8.8} [m]

###### *B1)*
> [!NOTE]
> **Question**
>
Select a proper probabilistic model. Indicate adequacy of your choice by plotting data in a proper probability paper. (Hint: choose from Weibull and Gumbel distributions)

*B2)*
> [!NOTE]
> **Question**
>
Estimate the parameters of the chosen probabilistic model using method of moments. Show fitted model together with the empirical distribution from the data.

Expected value: $E[X] = \alpha+0.5722 \beta$
Standard deviation: $STD[X] =1.28255\beta$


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




### (A2)
> [!NOTE]
> **Question**
>
> Determine the auto-correlation function for $𝑋(𝑡)$: $𝑅_{XX}(𝜏)$.

> [!TIP]
> **Hint**
>
>$$\int_{0}^{\infty} e^{-at^2} dt = \frac{1}{2}\sqrt{\frac{\pi}{a}} e^{-x^2/a}$$


### (A3)
A heave compensator is applied to compensate for the vertical motion of a platform because of the equipment. To control the system, it is important to predict the wave elevation after the present situation.

It is required that the correlation coefficient between the wave elevation at 𝑡 + Δ𝑡 and the wave elevation at 𝑡 should be larger than $0.95$:  

$$\rho_{X(t)X(t+\Delta t)} > 0.95$$

This requirement is to ensure a good prediction of the elevation at time 𝑡 + Δ𝑡 from $X(t)$.  

> [!NOTE]
> **Question**
>
> Based on the information and the results from (A2), determine the critical value of Δ𝑡 when Ω is given to fulfill the requirements.

