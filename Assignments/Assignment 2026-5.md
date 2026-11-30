

---
# **Problem 1: Modeling of waves and short-term wave statistics**

The Pierson-Moskowiz spectrum reads:

$$S_{\Xi\Xi}\left(f\right)=\ 0.3125{h_s}^2{t_p}^{-4}f^{-5}exp\left\lbrace-1.25{t_p}^{-4}f^{-4}\right\rbrace$$

$h_s$ is the significant wave height and, $t_p$ is the spectral peak period, f is the wave frequency in Hz.


### *a) Basics about a wave spectrum* 
Select $h_s = 9m$ and $t_p = 12s$. 

> [!NOTE]
> **Question**
>
> The task is to draw the wave spectrum as function of frequency (can choose 5-20 points for connecting to a curve, both hand-drawn graph or computer-plotted graphs are Ok) first. Please determine the variance and the second order moment by numerical integration. What is the ratio between $H_s$ and your calculated standard deviation? Please also calculate the expected zero-up-crossing period.

> [!TIP]
> **Hint**
>
>The spectral moments of the Pierson-Moskowitz spectrum are given by the integrals:
>- Zeroth-order spectral moment ($m_{\Xi,0}$):
>
>$$
>\begin{aligned}
>m_{\Xi,0} &= \int_0^\infty S_{\Xi\Xi}(f)\thinspace df \\
>&= \int_0^\infty 0.3125{h_s}^2{t_p}^{-4}f^{-5}\exp\left\lbrace-1.25{t_p}^{-4}f^{-4}\right\rbrace df = \frac{h_s^2}{16}
>\end{aligned}
>$$
>
>- Second-order spectral moment ($m_{\Xi,2}$):
>
>$$
>\begin{aligned}
>m_{\Xi,2} &= \int_0^\infty f^2 S_{\Xi\Xi}(f)\thinspace df \\
>&= \int_0^\infty 0.3125{h_s}^2{t_p}^{-4}f^{-3}\exp\left\lbrace-1.25{t_p}^{-4}f^{-4}\right\rbrace df = \frac{\sqrt{5\pi}}{32}\frac{h_s^2}{t_p^2}
>\end{aligned}
>$$
>
>The average zero up-crossing period can be identified by 
>
>$$t_{m02} = \sqrt{\frac{m_{\Xi,0}}{m_{\Xi,2}}}$$
>
>$m_{\Xi,0}$ is the zeroth order spectral moment.
>$m_{\Xi,2}$ is the 2nd order spectral moment.

### *b) Probability of the maximum over a duration*
Assume that the sea surface process is Gaussian distributed and select the proper distribution function for crest heights (crest height = largest height between adjacent zero-up-crossings).

> [!TIP]
> **Hint**
>
>Crest height of narrow-banded Gaussian stationary process follows a Rayleigh distribution.

> [!NOTE]
> **Question**
>
> Please formulate the distribution of the characteristic largest crest height for a 600-second window (optional for 1800s, 1 hour and 3 hours to see if 600s is appropriate). Please state the assumptions clearly.

### *c) Conditional distribution in short term*

Assume that the surface process can be taken to be a gaussian process. Denote the 3-hour maximum for the global crest height by $C_{3h}$. 
> [!NOTE]
> **Question**
>
> Please establish the distribution function for $C_{3h}$ for given $h_s$ and $t_p$. (For Gaussian process wave $H_s =4\sigma_{\Xi}$; Assume the expected zero-up crossing wave period can be expressed as $0.72 T_p$).



---
# **Problem 2: Modeling with regression model**

In offshore engineering, when full dynamic simulations across all sea states are computationally expensive, regression models (surrogate models) are often established from a limited number of short-term simulations to link environmental extremes to structural response extremes. 

Let $C_{3h}$ $[\text{m}]$ denote the 3-hour maximum wave crest height (whose probability distribution $F_{C_{3h}}(c \mid h_s, t_p)$ was established in **Problem 1e**), and let $S_{3h}$ $[\text{MPa}]$ denote the corresponding 3-hour maximum stress response at a critical hotspot of an offshore structure.

### *a) Linear regression for a linear equation

For a structure, the 3-hour maximum stress response $S_{3h}$ is assumed to have a linear relationship with the 3-hour maximum wave crest height $C_{3h}$:

$$\hat S_{3h} = b_0 + b_1 C_{3h}$$

From $n = 6$ short-term structural response simulations, the following dataset of 3-hour maximum crest heights $c_{3h}$ and corresponding maximum structural stresses $s_{3h}$ has created
based on measurements:

| Simulation No. $i$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **$c_{3h,i}$ $[\text{m}]$** | $4.0$ | $5.0$ | $6.0$ | $7.0$ | $8.0$ | $9.0$ |
| **$s_{3h,i}$ $[\text{MPa}]$** | $69.0$ | $86.0$ | $102.0$ | $113.0$ | $129.0$ | $146.0$ |

> [!NOTE]
> **Question**
>
>Using the ordinary least squares (OLS) method, estimate the linear regression coefficients $b_0$ and $b_1$ for the model $\hat S_{3h} = b_0 + b_1 C_{3h}$, and calculate the coefficient of determination $R^2$ to evaluate the quality of the fit.

> [!TIP]
> **Hint**
>
>For a simple linear regression model $\hat y_i = b_0 + b_1 x_i$ with $n$ observations $\lbrace(x_i, y_i)\rbrace_{i=1}^n$, minimizing the sum of squared errors $SSE = \sum_{i=1}^n (y_i - (b_0 + b_1 x_i))^2$ yields the normal equations in matrix form:
>
>$$
>\begin{bmatrix} n & \sum_{i=1}^n x_i \\
>\sum_{i=1}^n x_i & \sum_{i=1}^n x_i^2 \end{bmatrix} \begin{bmatrix} b_0 \\
>b_1 \end{bmatrix} = \begin{bmatrix} \sum_{i=1}^n y_i \\
>\sum_{i=1}^n x_i y_i \end{bmatrix}
>$$
>
>Solving for $b_1$ and $b_0$ explicitly gives the linear regression equations:
>
>$$
>\begin{aligned}
>b_1 &= \frac{n\sum_{i=1}^n x_i y_i - \left(\sum_{i=1}^n x_i\right)\left(\sum_{i=1}^n y_i\right)}{n\sum_{i=1}^n x_i^2 - \left(\sum_{i=1}^n x_i\right)^2} = \frac{\sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y})}{\sum_{i=1}^n (x_i - \bar{x})^2}, \\
>b_0 &= \bar{y} - b_1 \bar{x} = \frac{\sum_{i=1}^n y_i - b_1 \sum_{i=1}^n x_i}{n}
>\end{aligned}
>$$
>
>The coefficient of determination is given by:
>
>$$
>\begin{aligned}
>R^2 &= \frac{SSR}{SST} = 1 - \frac{SSE}{SST} \hspace{0.28em}(\text{being close to 1 means good fit}), \\
>SSR &= \sum_{i=1}^n (\hat y_i - \bar{y})^2, \qquad SST = \sum_{i=1}^n (y_i - \bar{y})^2
>\end{aligned}
>$$


### *b) Probability transfer for the linear structural response*

> [!NOTE]
> **Question**
>
>Using the fitted linear regression relationship $S_{3h} = b_0 + b_1 C_{3h}$ from *a)* and the probability distribution $F_{C_{3h}}(c \mid h_s, t_p)$ derived in **Problem 1e**, apply **probability transfer (transformation of variables)** to establish the cumulative distribution function (CDF) $F_{S_{3h}}(s \mid h_s, t_p)$ and probability density function (PDF) $f_{S_{3h}}(s \mid h_s, t_p)$ of the 3-hour maximum stress response $S_{3h}$. For the sea state $h_s = 9\text{ m}$ and $t_p = 12\text{ s}$, calculate the probability that the 3-hour maximum stress exceeds $145\text{ MPa}$.

> [!TIP]
> **Hint**
>
>For a monotonically increasing function $S = g(C)$ with inverse $C = g^{-1}(S)$:
>- **CDF transformation:** $F_S(s) = P(S \leq s) = F_C\big(g^{-1}(s)\big)$
>- **PDF transformation:** $f_S(s) = \frac{dF_S(s)}{ds} = f_C\big(g^{-1}(s)\big)\left|\frac{dc}{ds}\right|$



---
### *c) Non-linear equation with a cubic term (linearization and linear regression)* 
(==Optional==)

For a drag-dominated or geometrically non-linear offshore structure, the 3-hour maximum stress response $S_{3h}$ $[\text{MPa}]$ exhibits a non-linear cubic relationship with the 3-hour maximum wave crest height $C_{3h}$ $[\text{m}]$:

$$\hat S_{3h} = b_0 + b_1 C_{3h}^3$$

A set of $n = 6$ non-linear structural response simulations gives the following observations:

| Simulation No. $i$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **$c_{3h,i}$ $[\text{m}]$** | $4.0$ | $5.0$ | $6.0$ | $7.0$ | $8.0$ | $9.0$ |
| **$s_{3h,i}$ $[\text{MPa}]$** | $35.5$ | $52.0$ | $74.5$ | $105.0$ | $147.5$ | $202.5$ |

> [!NOTE]
> **Question**
>
>Explain how to **linearize** the non-linear cubic equation $\hat S_{3h} = b_0 + b_1 C_{3h}^3$ so that ordinary linear regression can be applied. Then, estimate the parameters $b_0$ and $b_1$ using linear regression on the linearized equation.

> [!TIP]
> **Hint**
>
>Although $\hat S_{3h} = b_0 + b_1 C_{3h}^3$ is non-linear in $C_{3h}$, it is **linear in the parameters** $b_0$ and $b_1$. By introducing the transformed predictor variable:
>
>$$X^\ast = C_{3h}^3$$
>
>the equation is linearized into the standard simple linear regression form:
>
>$$\hat S_{3h} = b_0 + b_1 X^\ast$$
>
>You can then regress $S_{3h}$ against $X^\ast$ using the same OLS linear regression equations from *a)*.


### *d) Probability transfer for the non-linear cubic structural response*
(==Optional==)

> [!NOTE]
> **Question**
>
>Using the fitted non-linear model $S_{3h} = b_0 + b_1 C_{3h}^3$ ($b_0 = 20.0\text{ MPa}$, $b_1 = 0.25\text{ MPa/m}^3$) from *c)* and the distribution $F_{C_{3h}}(c \mid h_s, t_p)$ from **Problem 1e**, apply **probability transfer (transformation of variables)** to derive the CDF $F_{S_{3h}}(s \mid h_s, t_p)$ and PDF $f_{S_{3h}}(s \mid h_s, t_p)$ of the non-linear stress response $S_{3h}$. For $h_s = 9\text{ m}$ and $t_p = 12\text{ s}$, calculate the probability that the 3-hour maximum stress exceeds $202.25\text{ MPa}$.

> [!TIP]
> **Hint**
>
>Since $C_{3h} \geq 0$ and $b_1 > 0$, the cubic response function $S_{3h} = g(C_{3h}) = b_0 + b_1 C_{3h}^3$ is strictly increasing on $C_{3h} \in [0, \infty)$. Solve for the inverse function $c = g^{-1}(s)$ and its derivative $\frac{dc}{ds}$, then apply:
>
>$$F_{S_{3h}}(s) = F_{C_{3h}}\big(g^{-1}(s)\big), \qquad f_{S_{3h}}(s) = f_{C_{3h}}\big(g^{-1}(s)\big)\left|\frac{dc}{ds}\right|$$


#### *e)* Assumption behind the usage of linear algebraic equation

> [!NOTE]
> **Question**
>
> For the sub-question a) and b), when this linear algebraic equation holds true, what condition should be met with? (Consider the exact system having dynamics)





---
# **Problem 3: short-term analysis with a linear one DoF dynamic system**


Figure below shows the simple dynamic system with one degree of freedom. The system is exposed to sinusoidal excitation external force:

$$x(t) = x_0 sin(\omega t)$$

![](../01_modeling%20floating%20system/Figs/massSpring1.png)
The particular solution of the response has the form: .

$$y_p = y_0 sin(\omega t-\phi)$$

We consider the same dynamic system with one degree of freedom as shown in Figure 1. The system properties are as follows:
- the mass is $m=1[kg]$
- the stiffness is $k=2.5[N/m]$
- the damping ratio

$$\zeta\ =\frac{c}{2m\omega_0}=0.05$$

Now the system is exposed to external load $X(t)$, which is a stationary Gaussian process with zero-mean and variance of $\sigma_X^2=1\ N^2$ . 
The spectral density function (single-sided spectrum) of $X(t)$, $S_{XX}\left(\omega\right)$ is expressed as:

$$
S_{XX}(\omega) = \begin{cases}2S_0, \hspace{0.28em}1<\omega<2\\
0, \hspace{0.28em}\hspace{0.28em}\hspace{0.28em}\hspace{0.28em}\hspace{0.28em}else\end{cases}
$$

### *1)* Spectral moment and variance
> [!NOTE]
> **Question**
>
> Please calculate $S_0$ based on the formula of spectral moments.

### *2)* 
> [!NOTE]
> **Question**
>
> Calculate the amplitude of the transfer function $|H(\omega)|$ of this system. Can calculate 10-20  values of $|H(\omega)|$ with respect to different $\omega$, and based on the given information, comment on the system behaviour.



### *3)* 
> [!NOTE]
> **Question**
>
> Determine the response spectrum of the displacement $Y(\omega)$, $S_{YY}(\omega)$. Please draw the response spectrum and calculate the variance of $Y(t)$ and the 2nd order spectral moment $m_{Y,2}$ using a few angular frequencies (or using the analytical integrals). 

> [!TIP]
> **Hint**
>
>For a lightly damped system where the resonance peak $\omega_0 = \sqrt{k/m}$ lies well inside the excitation band, the integrals of $|H(\omega)|^2$ can be approximated by the analytical white-noise integrals over $(0, \infty)$:
>- **Zeroth-order integral:**
>
>$$
>\begin{aligned}
>\int_0^\infty |H(\omega)|^2 \thinspace d\omega &= \int_0^\infty \frac{1}{(k-m\omega^2)^2 + c^2\omega^2} \thinspace d\omega \\
>&= \frac{\pi}{2kc} = \frac{\pi}{4\zeta k \sqrt{km}}
>\end{aligned}
>$$
>
>- **Second-order integral:**
>
>$$
>\begin{aligned}
>\int_0^\infty \omega^2 |H(\omega)|^2 \thinspace d\omega &= \int_0^\infty \frac{\omega^2}{(k-m\omega^2)^2 + c^2\omega^2} \thinspace d\omega \\
>&= \frac{\pi}{2mc} = \frac{\pi \omega_0}{4\zeta k m}
>\end{aligned}
>$$
>
>Over any finite interval $[\omega_1, \omega_2]$, the exact antiderivatives are also available analytically ($\omega_0 = \sqrt{k/m}$, $\omega_d = \omega_0\sqrt{1-\zeta^2}$):
>
>$$
>\begin{aligned}
>F_0(\omega) &= \int |H(\omega)|^2 \thinspace d\omega \\
>&= \frac{1}{4kc} \left[ \frac{\zeta}{\sqrt{1-\zeta^2}} \ln\left( \frac{\omega^2 + 2\omega_d\omega + \omega_0^2}{\omega^2 - 2\omega_d\omega + \omega_0^2} \right) + 2\arctan\left( \frac{\omega^2 - \omega_0^2}{2\zeta\omega_0\omega} \right) \right]
>\end{aligned}
>$$
>
>$$
>\begin{aligned}
>F_2(\omega) &= \int \omega^2 |H(\omega)|^2 \thinspace d\omega \\
>&= \frac{1}{4mc} \left[ -\frac{\zeta}{\sqrt{1-\zeta^2}} \ln\left( \frac{\omega^2 + 2\omega_d\omega + \omega_0^2}{\omega^2 - 2\omega_d\omega + \omega_0^2} \right) + 2\arctan\left( \frac{\omega^2 - \omega_0^2}{2\zeta\omega_0\omega} \right) \right]
>\end{aligned}
>$$

### *4)* 
> [!NOTE]
> **Question**
>
> Assume the stationary excitation lasts for a short-term duration of $T = 600\text{ s}$ (or $3\text{ hours} = 10800\text{ s}$). 
>1. Estimate the expected zero-up-crossing period $t_{m02}$, the number of zero-up-crossings $N$, and the distribution of the short-term extreme response $Y_{\max}$ assuming the response is a narrow-banded Gaussian process (Rayleigh distribution for crests). Calculate the characteristic largest response $\tilde Y_N$ using the Rayleigh distribution of exceedance probability $1/N$.
>
>2. Compare the **Rayleigh distribution** and the **Rice distribution** for modeling the maxima (peaks) of a Gaussian process. Under what spectral bandwidth condition does the Rice distribution reduce to the Rayleigh distribution, and why is the Rayleigh approximation reasonable for the resonant response $Y(t)$ in this problem? (==Optional==)

> [!TIP]
> **Hint**
>
>For a general stationary zero-mean Gaussian process with spectral bandwidth parameter $\epsilon = \sqrt{1 - \frac{m_2^2}{m_0 m_4}}$ (or irregularity factor $\alpha = \frac{m_2}{\sqrt{m_0 m_4}} = \sqrt{1-\epsilon^2}$):
>- **Rice distribution** (exact distribution of local maxima $A$, normalized as $\eta = A/\sqrt{m_0}$):
>
>$$f_{\eta}(\eta) = \frac{1}{\sqrt{2\pi}}\left[ \epsilon \exp\left(-\frac{\eta^2}{2\epsilon^2}\right) + \sqrt{1-\epsilon^2}\thinspace\eta\exp\left(-\frac{\eta^2}{2}\right)\Phi\left(\frac{\eta\sqrt{1-\epsilon^2}}{\epsilon}\right) \right]$$
>
>- **Rayleigh distribution** (narrow-band limit $\epsilon \to 0, \alpha \to 1$):
>
>$$f_{C_G}(y) = \frac{y}{\sigma_Y^2}\exp\left(-\frac{y^2}{2\sigma_Y^2}\right), \qquad F_{C_G}(y) = 1 - \exp\left(-\frac{y^2}{2\sigma_Y^2}\right)$$
>
>- **4th-order spectral moment integral** over $[\omega_1, \omega_2]$ (using $\omega^4 = (k - m\omega^2)^2 + c^2\omega^2 + (2km - c^2)\omega^2 - k^2$ with $m=1$):
>
>$$F_4(\omega) = \int \omega^4 |H(\omega)|^2 \thinspace d\omega = \omega + (2k - c^2)F_2(\omega) - k^2 F_0(\omega)$$



---
# **Problem 4: Long-term analysis**

In offshore structural and marine operations design, long-term extreme values must be estimated for specified return periods $T_R$ (or annual exceedance probabilities $q = 1/T_R$) by combining short-term response statistics with long-term environmental statistics.

### *1) Exceedance probabilities $q$ and return periods (Poisson process)*

From long-term North Sea hindcast data (sampled every $3\text{ hours}$, so there are $N_{\text{3h,yr}} = \frac{365 \times 24}{3} = 2920$ sea states per year), the 3-hour significant wave height $H_s$ in a critical directional sector (which accounts for $P_{\text{sec}} = 47.2$% $= 0.472$ of all observations) is fitted by a 2-parameter Weibull distribution:

$$F_{H_s}(h) = 1 - \exp\left\lbrace -\left(\frac{h}{\alpha}\right)^\beta \right\rbrace, \qquad \alpha = 3.23\text{ m}, \quad \beta = 1.75$$

> [!NOTE]
> **Question**
>
>1. Estimate the extreme significant wave heights $h_q$ in the given sector corresponding to annual exceedance probabilities of $q = 0.63$ (1-year return period), $q = 0.1$ ($10\text{-year}$), $q = 0.01$ ($100\text{-year}$, ULS), and $q = 0.0001$ ($10\thinspace000\text{-year}$, ALS).
>2. Explain why $q = 0.63$ is used for the 1-year return period value, and explain how the exceedance probability per 3-hour sea state relates to the annual exceedance probability $q$.

> [!TIP]
> **Hint**
>
>- In one year, the expected number of 3-hour sea states occurring in the target directional sector is:
>
>$$N_{\text{sec,yr}} = 2920 \times P_{\text{sec}}$$
>
>- For a return period $T_R$ years with annual exceedance rate $\lambda = 1/T_R$, the number of exceedances $K$ in duration $T$ follows a **Poisson counting process**:
>
>$$P(K = k) = \frac{(\lambda T)^k e^{-\lambda T}}{k!}$$
>
>- The 3-hour exceedance probability corresponding to annual exceedance probability $q$ is:
>
>$$1 - F_{H_s}(h_q) = \frac{q}{2920\thinspace P_{\text{sec}}}, \qquad h_q = \alpha \left[ -\ln\left( \frac{q}{2920\thinspace P_{\text{sec}}} \right) \right]^{1/\beta}$$


### *2) 50-year return value from different reference time windows (Annual maxima vs. 1-hour maxima)*

When calculating the $T_R = 50\text{-year}$ return value (annual exceedance probability $q = \frac{1}{50} = 0.02$), we need to pay attention to the **reference time window** of the given probability distribution.

Consider two different environmental/response variables measured at an offshore site:
- **Case A (Annual maxima distribution):** The distribution of the **annual maximum** wind speed $U_{\text{1yr}}$ $[\text{m/s}]$ has already been fitted to yearly maxima using a Gumbel distribution:

  $$F_{U_{\text{1yr}}}(u) = \exp\left\lbrace -\exp\left( -\frac{u - \mu_U}{\beta_U} \right) \right\rbrace, \qquad \mu_U = 28.0\text{ m/s}, \quad \beta_U = 3.0\text{ m/s}$$

- **Case B (1-hour maxima distribution):** The distribution of the **1-hour maximum** wave crest elevation $C_{\text{1h}}$ $[\text{m}]$ for arbitrary 1-hour sea states is modeled by a 2-parameter Weibull distribution:

  $$F_{C_{\text{1h}}}(c) = 1 - \exp\left\lbrace -\left(\frac{c}{\alpha_C}\right)^{\beta_C} \right\rbrace, \qquad \alpha_C = 2.20\text{ m}, \quad \beta_C = 1.60$$

> [!NOTE]
> **Question**
>
>Calculate the **50-year return value** ($q = 0.02$ per year) for both **Case A** ($u_{50\text{yr}}$ from the annual maxima distribution) and **Case B** ($c_{50\text{yr}}$ from the 1-hour maxima distribution). Explain the fundamental difference in how the exceedance probability is set up in the two cases.

> [!TIP]
> **Hint**
>
>The exceedance probability per reference event must match the number of reference events $N_{\text{yr}}$ in one year:
>
>$$1 - F_{X_{\Delta t}}(x_{T_R}) = \frac{q}{N_{\text{yr}}} = \frac{1}{T_R \cdot N_{\text{yr}}}$$
>
>- **If the distribution is already for annual maxima ($\Delta t = 1\text{ year}$):** There is $N_{\text{yr}} = 1$ annual maximum per year, so:
>
>  $$
>  \begin{aligned}
>  1 - F_{X_{\text{1yr}}}(x_{50\text{yr}}) &= q = \frac{1}{50} = 0.02 \\
>  \Longrightarrow \quad F_{X_{\text{1yr}}}(x_{50\text{yr}}) &= 1 - 0.02 = 0.98
>  \end{aligned}
>  $$
>
>- **If the distribution is for 1-hour maxima ($\Delta t = 1\text{ hour}$):** There are $N_{\text{yr}} = 365 \times 24 = 8760$ one-hour intervals per year, so:
>
>  $$1 - F_{X_{\text{1h}}}(x_{50\text{yr}}) = \frac{q}{8760} = \frac{1}{50 \times 8760} = \frac{1}{438\thinspace000}$$


### *3) Long-term heave response distribution using Gumbel, 2-parameter Weibull, and 3-parameter Weibull models*
(==Optional==)

For a floating offshore platform, the **full long-term distribution** of the 3-hour maximum heave motion $Z_{3h}$ $[\text{m}]$ is obtained by integrating the short-term conditional distribution $F_{Z_{3h} \mid H_s, T_p, U_c}(z \mid h, t, u)$ over the long-term joint probability density function of significant wave height $H_s$, peak period $T_p$, and current speed $U_c$:

$$F_{Z_{3h}}(z) = \iiint F_{Z_{3h} \mid H_s, T_p, U_c}(z \mid h, t, u)\thinspace f_{H_s, T_p, U_c}(h, t, u)\thinspace dh\thinspace dt\thinspace du$$

After numerically evaluating this triple integral across all sea states in the scatter diagram, engineers fit parametric probability models to approximate the resulting long-term 3-hour heave distribution $F_{Z_{3h}}(z)$. Three candidate parametric distributions are fitted to the long-term integral data:
1. **Gumbel distribution:**

   $$F_{Z_{3h}}^{\text{Gumbel}}(z) = \exp\left\lbrace -\exp\left( -\frac{z - \mu}{\beta_G} \right) \right\rbrace, \qquad \mu = 1.20\text{ m}, \quad \beta_G = 0.45\text{ m}$$

2. **2-parameter Weibull distribution:**

   $$F_{Z_{3h}}^{\text{W2}}(z) = 1 - \exp\left\lbrace -\left(\frac{z}{\alpha_2}\right)^{\beta_2} \right\rbrace, \qquad \alpha_2 = 1.50\text{ m}, \quad \beta_2 = 1.40$$

3. **3-parameter Weibull distribution:**

   $$F_{Z_{3h}}^{\text{W3}}(z) = 1 - \exp\left\lbrace -\left(\frac{z - \gamma}{\alpha_3}\right)^{\beta_3} \right\rbrace \quad (z \geq \gamma), \qquad \alpha_3 = 1.20\text{ m}, \quad \beta_3 = 1.25, \quad \gamma = 0.30\text{ m}$$

> [!NOTE]
> **Question**
>
>Using each of the three fitted long-term 3-hour heave distributions (**Gumbel**, **2-parameter Weibull**, and **3-parameter Weibull**), calculate the **100-year return period** ($q = 0.01$ per year) extreme heave response $z_{100\text{yr}}$. Compare the three predictions and explain why they differ in the upper tail.

> [!TIP]
> **Hint**
>
>Since $F_{Z_{3h}}(z)$ is the long-term distribution of the **3-hour maximum** heave response, there are $N_{\text{yr}} = 2920$ three-hour sea states per year. For the 100-year return value ($q = 0.01$), the 3-hour exceedance probability is:
>
>$$p_{3h} = 1 - F_{Z_{3h}}(z_{100\text{yr}}) = \frac{q}{2920} = \frac{0.01}{2920} \approx 3.4247 \times 10^{-6}$$
>
>Invert each CDF to express $z_{100\text{yr}}$ in terms of $p_{3h}$:
>- **Gumbel:** $z_{100\text{yr}} = \mu - \beta_G \ln\big(-\ln(1 - p_{3h})\big) \approx \mu - \beta_G \ln(p_{3h})$ (since $\ln(1 - p_{3h}) \approx -p_{3h}$ for $p_{3h} \ll 1$)
>- **2-parameter Weibull:** $z_{100\text{yr}} = \alpha_2 \big(-\ln(p_{3h})\big)^{1/\beta_2}$
>- **3-parameter Weibull:** $z_{100\text{yr}} = \gamma + \alpha_3 \big(-\ln(p_{3h})\big)^{1/\beta_3}$


### *4) Combined wave ($H_s$) and current ($U_c$) distributions, design combinations, and variable transformation* 
(==Optional==)

An offshore structure (such as a slender riser, jacket leg, or fish cage mooring system) is subjected to simultaneous wave loading effect (characterized by significant wave height $H_s$ $[\text{m}]$) and ocean current loading effect (characterized by current velocity $U_c$ $[\text{m/s}]$). 

Both $H_s$ and $U_c$ for arbitrary 3-hour sea states ($N_{\text{per yr}} = 2920$) are assumed to follow **2-parameter Weibull distributions**:

$$F_{H_s}(h) = 1 - \exp\left\lbrace -\left(\frac{h}{\alpha_H}\right)^{\beta_H} \right\rbrace, \qquad \alpha_H = 3.0\text{ m}, \quad \beta_H = 1.50$$

$$F_{U_c}(u) = 1 - \exp\left\lbrace -\left(\frac{u}{\alpha_U}\right)^{\beta_U} \right\rbrace, \qquad \alpha_U = 0.40\text{ m/s}, \quad \beta_U = 1.80$$

The structural response $R$ $[\text{kN}]$ (e.g., total quasi-static base shear or mooring line tension) is **linear in $H_s$** and **cubic in $U_c$**:

$$R(H_s, U_c) = R_H + R_U = c_1 H_s + c_2 U_c^3, \qquad c_1 = 20\text{ kN/m}, \quad c_2 = 150\text{ kN}/(\text{m/s})^3$$

Offshore design guidelines (e.g., NORSOK N-003 / DNV) note that the 100-year wave and 100-year current rarely peak at the exact same instant, and therefore specify different return-period combinations $(T_{R,H}, T_{R,U})$ to approximate the 100-year total response:
- **Combo 1 (Wave-dominated guideline):** $100\text{-year } H_s$ ($q_H = 0.01$) combined with $10\text{-year } U_c$ ($q_U = 0.10$).
- **Combo 2 (Current-dominated guideline):** $10\text{-year } H_s$ ($q_H = 0.10$) combined with $100\text{-year } U_c$ ($q_U = 0.01$).
- **Combo 3 (Conservative simultaneous extreme):** $100\text{-year } H_s$ ($q_H = 0.01$) combined with $100\text{-year } U_c$ ($q_U = 0.01$).

> [!NOTE]
> **Question**
>
>1. Using transformation of variables, derive the probability distribution (CDF and PDF) of the wave-induced response component $R_H = c_1 H_s$ and the current-induced response component $R_U = c_2 U_c^3$. Show that both $R_H$ and $R_U$ also follow 2-parameter Weibull distributions, and identify their transformed scale and shape parameters.
>2. Calculate the $10\text{-year}$ ($q = 0.10$) and $100\text{-year}$ ($q = 0.01$) return values of $H_s$ and $U_c$ (with $N_{\text{yr}} = 2920$). Evaluate the total structural response $R(H_s, U_c) = c_1 H_s + c_2 U_c^3$ under **Combo 1**, **Combo 2**, and **Combo 3**, and discuss the effects of the different combinations and the cubic current nonlinearity.

> [!TIP]
> **Hint**
>
>- **Power transformation of a Weibull variable:** If $X \sim \text{Weibull}(\alpha, \beta)$ with $F_X(x) = 1 - \exp\lbrace-(x/\alpha)^\beta\rbrace$, and $Y = c X^k$ ($c > 0, k > 0$), then the inverse is $x = g^{-1}(y) = (y/c)^{1/k}$. Substituting into $F_X$ gives:
>
>  $$F_Y(y) = F_X\left(\left(\frac{y}{c}\right)^{1/k}\right) = 1 - \exp\left\lbrace -\left( \frac{y}{c\thinspace\alpha^k} \right)^{\frac{\beta}{k}} \right\rbrace$$
>
>  which is a new **2-parameter Weibull distribution** with transformed scale parameter $\alpha_Y = c\thinspace\alpha^k$ and transformed shape parameter $\beta_Y = \frac{\beta}{k}$!
>- For a 3-hour sea state distribution ($N_{\text{yr}} = 2920$), the return value for annual exceedance probability $q$ is:
>
>  $$x_q = \alpha \left[ -\ln\left(\frac{q}{2920}\right) \right]^{1/\beta}$$
