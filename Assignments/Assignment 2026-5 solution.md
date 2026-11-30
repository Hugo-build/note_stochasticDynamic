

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


> [!TIP]
> **Solution**
>
> For $h_s = 9m$ and $t_p = 12s$, the spectrum plot is as follows:
>
![](figs/sol_pmSpectrum.png)
The variance (0th moment) and the 2nd moment of the wave spectrum are found numerically by:

$$\sigma_{\Xi}^2 = m_{\Xi,0} = \int_0^\infty S_{\Xi\Xi}(f) df = 5.06 [m^2]$$

$$m_{\Xi,2} \int_0^\infty f^2 S_{\Xi\Xi}(f) df = 0.068 [m^2Hz^2]$$

The ratio between $Hs$ and calculated standard deviation is found as:

$$\frac{H_s}{\sqrt{\sigma_\Xi^2}} = \frac{9m}{2.25m} =4.0$$

The average zero-up-crossing period is found as:

$$t_{m02}=\frac{m_{\Xi,0}}{m_{\Xi,2}} = 8.6 s$$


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

> [!TIP]
> **Solution**
>
>we can calculate the number of waves using
>
>$$N=\frac{T}{t_{m02}}$$
>
>We find largest global crest height as 
>
>$$\tilde{C_N} = \sigma_\Xi \sqrt{2 \ln{N}}$$
>
>And we have:
![](figs/Screenshot%202024-10-13%20at%2014.02.38.png)
>
Then, we establish the distribution function for the largest in 600 seconds.
We use Rayleigh's distribution to describe the crest height.

$$F_{C}(c) = 1-\exp\lbrace-\frac{1}{2}(\frac{c}{\sigma_\Xi})^2\rbrace, \sigma_\Xi=2.25$$

$$
\begin{aligned}F_{C_{600s}}(c) =& P[(C_1\leq c)\cap(C_2\leq c)\cap...\cap(C_{N_{600s}}\leq c)] \\
\\
&\text{Assume each crest height is in dependent from each other} \\
\\
=& P[C_1\leq c]P[C_2\leq c]...P[C_{N_{600s}}\leq c] \\
=&[F_{C_G}(c)]^{N_{600s}} \\
=& \left[1-\exp\lbrace-\frac{1}{2}(\frac{c}{\sigma_\Xi})^2\rbrace\right]^{N_{600s}}\end{aligned}
$$


### *c) Conditional distribution in short term*

Assume that the surface process can be taken to be a gaussian process. Denote the 3-hour maximum for the global crest height by $C_{3h}$. 
> [!NOTE]
> **Question**
>
> Please establish the distribution function for $C_{3h}$ for given $h_s$ and $t_p$. (For Gaussian process wave $H_s =4\sigma_{\Xi}$; Assume the expected zero-up crossing wave period can be expressed as $0.72 T_p$).

> [!TIP]
> **Solution**
>
>The wave crests' height are Rayleigh distributed. 
>
>$$F_{C}(c) =1-\exp\lbrace-\frac{1}{2}(\frac{c}{\sigma_\Xi})^2\rbrace$$
>
>The distribution of 3-hour maximum global crest height $C_{3h}$ for given hs and tp is:
>
>$$
>\begin{aligned}F_{C_{3h}}(c|h_s, t_p) =& \left[1-\exp\lbrace-\frac{1}{2}(\frac{c}{\sigma_\Xi})^2\rbrace\right]^{N_{3h}}\\
>=& \left[1-\exp\lbrace-\frac{1}{2}(\frac{4c}{h_s})^2\rbrace\right]^{10800/0.72 t_p}\end{aligned}
>$$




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

> [!TIP]
> **Solution**
>
>**Step 1: Compute the required summation terms from the dataset**
>Let $x_i = c_{3h,i}$ and $y_i = s_{3h,i}$ with $n = 6$:
>
>$$
>\begin{aligned}
>\sum_{i=1}^6 x_i &= 4.0 + 5.0 + 6.0 + 7.0 + 8.0 + 9.0 = 39.0, \qquad \bar{x} = \frac{39.0}{6} = 6.5\text{ m} \\
>\sum_{i=1}^6 y_i &= 69.0 + 86.0 + 102.0 + 113.0 + 129.0 + 146.0 = 645.0, \qquad \bar{y} = \frac{645.0}{6} = 107.5\text{ MPa} \\
>\sum_{i=1}^6 x_i^2 &= 4^2 + 5^2 + 6^2 + 7^2 + 8^2 + 9^2 = 271.0 \\
>\sum_{i=1}^6 x_i y_i &= 4(69) + 5(86) + 6(102) + 7(113) + 8(129) + 9(146) = 4455.0
>\end{aligned}
>$$
>
>**Step 2: Solve the linear regression equations for $b_0$ and $b_1$**
>Setting up the matrix equation:
>
>$$
>\begin{bmatrix} 6 & 39 \\
>39 & 271 \end{bmatrix} \begin{bmatrix} b_0 \\
>b_1 \end{bmatrix} = \begin{bmatrix} 645 \\
>4455 \end{bmatrix}
>$$
>
>Using the explicit OLS formulas:
>
>$$
>\begin{aligned}
>b_1 &= \frac{6(4455.0) - (39.0)(645.0)}{6(271.0) - (39.0)^2} \\
>&= \frac{26730 - 25155}{1626 - 1521} = \frac{1575}{105} = 15.0\text{ MPa/m}
>\end{aligned}
>$$
>
>$$b_0 = \bar{y} - b_1 \bar{x} = 107.5 - 15.0 \times 6.5 = 10.0\text{ MPa}$$
>
>Thus, the fitted linear regression model is:
>
>$$\hat S_{3h} = 10.0 + 15.0\thinspace C_{3h}\text{ [MPa]}$$
>
>**Step 3: Check the quality of fit ($R^2$)**
>The predicted values are $\hat{y} = [70.0, 85.0, 100.0, 115.0, 130.0, 145.0]\text{ MPa}$, giving residuals $e_i = y_i - \hat y_i = [-1.0, 1.0, 2.0, -2.0, -1.0, 1.0]\text{ MPa}$.
>
>$$
>\begin{aligned}
>SSE &= \sum_{i=1}^6 e_i^2 = (-1)^2 + 1^2 + 2^2 + (-2)^2 + (-1)^2 + 1^2 = 12.0 \\
>SSR &= \sum_{i=1}^6 (\hat y_i - \bar{y})^2 = 3937.5, \qquad SST = SSR + SSE = 3949.5 \\
>R^2 &= \frac{SSR}{SST} = \frac{3937.5}{3949.5} \approx 0.9970
>\end{aligned}
>$$
>
>An $R^2$ of $0.997$ indicates an excellent linear fit.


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

> [!TIP]
> **Solution**
>
>**1. Derive the CDF $F_{S_{3h}}(s \mid h_s, t_p)$:**
>Since $S_{3h} = g(C_{3h}) = b_0 + b_1 C_{3h}$ with $b_1 = 15.0 > 0$ is a strictly increasing function of $C_{3h}$, the inverse transformation is:
>
>$$c = g^{-1}(s) = \frac{s - b_0}{b_1}, \qquad \frac{dc}{ds} = \frac{1}{b_1} \qquad (s \geq b_0)$$
>
>By transformation of variables, the CDF of $S_{3h}$ is:
>
>$$
>\begin{aligned}
>F_{S_{3h}}(s \mid h_s, t_p) &= P(S_{3h} \leq s \mid h_s, t_p) = P\left(b_0 + b_1 C_{3h} \leq s \hspace{0.28em}\middle|\hspace{0.28em} h_s, t_p\right) \\
>&= P\left(C_{3h} \leq \frac{s - b_0}{b_1} \hspace{0.28em}\middle|\hspace{0.28em} h_s, t_p\right) = F_{C_{3h}}\left(\frac{s - b_0}{b_1} \hspace{0.28em}\middle|\hspace{0.28em} h_s, t_p\right)
>\end{aligned}
>$$
>
>Substituting $F_{C_{3h}}(c \mid h_s, t_p)$ from **Problem 1e** (with $N_{3h} = \frac{10800}{0.72 t_p}$):
>
>$$F_{S_{3h}}(s \mid h_s, t_p) = \left[ 1 - \exp\left\lbrace -\frac{1}{2}\left( \frac{4(s - b_0)}{b_1 h_s} \right)^2 \right\rbrace \right]^{\frac{10800}{0.72 t_p}}, \qquad s \geq b_0$$
>
>With $b_0 = 10.0\text{ MPa}$ and $b_1 = 15.0\text{ MPa/m}$:
>
>$$F_{S_{3h}}(s \mid h_s, t_p) = \left[ 1 - \exp\left\lbrace -\frac{1}{2}\left( \frac{4(s - 10.0)}{15.0\thinspace h_s} \right)^2 \right\rbrace \right]^{\frac{10800}{0.72 t_p}}, \qquad s \geq 10.0\text{ MPa}$$
>
>**2. Derive the PDF $f_{S_{3h}}(s \mid h_s, t_p)$:**
>Differentiating $F_{S_{3h}}(s \mid h_s, t_p)$ with respect to $s$ (or applying $f_{S_{3h}}(s) = f_{C_{3h}}(g^{-1}(s))\left|\frac{dc}{ds}\right|$):
>
>$$
>\begin{aligned}
>f_{S_{3h}}(s \mid h_s, t_p) &= \frac{N_{3h}}{b_1} \left[ 1 - \exp\left\lbrace -\frac{1}{2}\left( \frac{4(s - b_0)}{b_1 h_s} \right)^2 \right\rbrace \right]^{N_{3h} - 1} \\
>&\quad \times \frac{16(s - b_0)}{b_1 h_s^2} \exp\left\lbrace -\frac{1}{2}\left( \frac{4(s - b_0)}{b_1 h_s} \right)^2 \right\rbrace
>\end{aligned}
>$$
>
>**3. Numerical evaluation for $h_s = 9\text{ m}$, $t_p = 12\text{ s}$, and $s = 145\text{ MPa}$:**
>- Number of waves in 3 hours: $N_{3h} = \frac{10800}{0.72 \times 12} = 1250$.
>- Corresponding crest height: $c = \frac{145 - 10.0}{15.0} = 9.0\text{ m}$.
>- Cumulative probability:
>
>$$
>\begin{aligned}
>F_{S_{3h}}(145 \mid 9, 12) &= \left[ 1 - \exp\left\lbrace -\frac{1}{2}\left( \frac{4 \times 9.0}{9.0} \right)^2 \right\rbrace \right]^{1250} \\
>&= \left( 1 - e^{-8} \right)^{1250} \approx (1 - 0.00033546)^{1250} \approx 0.6574
>\end{aligned}
>$$
>
>- Exceedance probability:
>
>$$
>\begin{aligned}
>P(S_{3h} > 145\text{ MPa} \mid h_s = 9\text{ m}, t_p = 12\text{ s}) &= 1 - F_{S_{3h}}(145 \mid 9, 12) \\
>&= 1 - 0.6574 = 0.3426\text{ (or } 34.26\text{ percent} \text{)}
>\end{aligned}
>$$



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

> [!TIP]
> **Solution**
>
>**Step 1: Linearize the cubic equation**
>Define the transformed input variable $X^\ast = C_{3h}^3$ $[\text{m}^3]$. The non-linear equation becomes linear with respect to $X^\ast$:
>
>$$\hat S_{3h} = b_0 + b_1 X^\ast$$
>
>Transforming the observed $c_{3h,i}$ values into $x_i^\ast = c_{3h,i}^3$:
>
>| $i$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
>| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
>| **$c_{3h,i}$ $[\text{m}]$** | $4.0$ | $5.0$ | $6.0$ | $7.0$ | $8.0$ | $9.0$ |
>| **$x_i^\ast = c_{3h,i}^3$ $[\text{m}^3]$** | $64$ | $125$ | $216$ | $343$ | $512$ | $729$ |
>| **$s_{3h,i}$ $[\text{MPa}]$** | $35.5$ | $52.0$ | $74.5$ | $105.0$ | $147.5$ | $202.5$ |
>
>**Step 2: Compute the OLS sums for $(x_i^\ast, s_{3h,i})$**
>With $n = 6$ and $y_i = s_{3h,i}$:
>
>$$
>\begin{aligned}
>\sum_{i=1}^6 x_i^\ast &= 64 + 125 + 216 + 343 + 512 + 729 = 1989, \qquad \bar{x}^\ast = \frac{1989}{6} = 331.5\text{ m}^3 \\
>\sum_{i=1}^6 y_i &= 35.5 + 52.0 + 74.5 + 105.0 + 147.5 + 202.5 = 617.0, \qquad \bar{y} = \frac{617.0}{6} = 102.833\text{ MPa} \\
>\sum_{i=1}^6 (x_i^\ast)^2 &= 64^2 + 125^2 + 216^2 + 343^2 + 512^2 + 729^2 = 977\thinspace611 \\
>\sum_{i=1}^6 x_i^\ast y_i &= 64(35.5) + 125(52.0) + 216(74.5) + 343(105.0) + 512(147.5) + 729(202.5) = 284\thinspace021.5
>\end{aligned}
>$$
>
>**Step 3: Estimate $b_1$ and $b_0$**
>
>$$
>\begin{aligned}
>b_1 &= \frac{n\sum_{i=1}^6 x_i^\ast y_i - \left(\sum_{i=1}^6 x_i^\ast\right)\left(\sum_{i=1}^6 y_i\right)}{n\sum_{i=1}^6 (x_i^\ast)^2 - \left(\sum_{i=1}^6 x_i^\ast\right)^2} \\
>&= \frac{6(284\thinspace021.5) - (1989)(617.0)}{6(977\thinspace611) - (1989)^2} = \frac{476\thinspace916}{1\thinspace909\thinspace545} \approx 0.250\text{ MPa/m}^3
>\end{aligned}
>$$
>
>$$b_0 = \bar{y} - b_1 \bar{x}^\ast = 102.833 - 0.249753 \times 331.5 \approx 20.04\text{ MPa} \approx 20.0\text{ MPa}$$
>
>Substituting back $X^\ast = C_{3h}^3$, the fitted non-linear regression model is:
>
>$$\hat S_{3h} = 20.0 + 0.25\thinspace C_{3h}^3\text{ [MPa]}$$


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

> [!TIP]
> **Solution**
>
>**1. Inverse transformation and Jacobian derivative:**
>From $s = g(c) = b_0 + b_1 c^3$ (for $c \geq 0$, $s \geq b_0$), the inverse relation is:
>
>$$c = g^{-1}(s) = \left( \frac{s - b_0}{b_1} \right)^{1/3}, \qquad s \geq b_0$$
>
>The derivative of the inverse transformation with respect to $s$ is:
>
>$$\frac{dc}{ds} = \frac{1}{3 b_1} \left( \frac{s - b_0}{b_1} \right)^{-2/3} > 0$$
>
>**2. Derive the CDF $F_{S_{3h}}(s \mid h_s, t_p)$:**
>Since $g(c)$ is strictly increasing for $c \geq 0$:
>
>$$
>\begin{aligned}
>F_{S_{3h}}(s \mid h_s, t_p) &= P\left(b_0 + b_1 C_{3h}^3 \leq s \hspace{0.28em}\middle|\hspace{0.28em} h_s, t_p\right) \\
>&= P\left(C_{3h} \leq \left(\frac{s - b_0}{b_1}\right)^{1/3} \hspace{0.28em}\middle|\hspace{0.28em} h_s, t_p\right) \\
>&= F_{C_{3h}}\left( \left(\frac{s - b_0}{b_1}\right)^{1/3} \hspace{0.28em}\middle|\hspace{0.28em} h_s, t_p \right)
>\end{aligned}
>$$
>
>Substituting $F_{C_{3h}}(c \mid h_s, t_p)$ from **Problem 1e**:
>
>$$F_{S_{3h}}(s \mid h_s, t_p) = \left[ 1 - \exp\left\lbrace -\frac{8}{h_s^2}\left( \frac{s - b_0}{b_1} \right)^{2/3} \right\rbrace \right]^{\frac{10800}{0.72 t_p}}, \qquad s \geq b_0$$
>
>With $b_0 = 20.0\text{ MPa}$ and $b_1 = 0.25\text{ MPa/m}^3$:
>
>$$F_{S_{3h}}(s \mid h_s, t_p) = \left[ 1 - \exp\left\lbrace -\frac{8}{h_s^2}\big( 4(s - 20.0) \big)^{2/3} \right\rbrace \right]^{\frac{10800}{0.72 t_p}}, \qquad s \geq 20.0\text{ MPa}$$
>
>**3. Derive the PDF $f_{S_{3h}}(s \mid h_s, t_p)$:**
>Using $f_{S_{3h}}(s \mid h_s, t_p) = f_{C_{3h}}\big(g^{-1}(s) \mid h_s, t_p\big)\left|\frac{dc}{ds}\right|$ with $N_{3h} = \frac{10800}{0.72 t_p}$:
>
>$$
>\begin{aligned}
>f_{S_{3h}}(s \mid h_s, t_p) &= \frac{16 N_{3h}}{3 b_1 h_s^2} \left( \frac{s - b_0}{b_1} \right)^{-1/3} \exp\left\lbrace -\frac{8}{h_s^2}\left( \frac{s - b_0}{b_1} \right)^{2/3} \right\rbrace \\
>&\quad \times \left[ 1 - \exp\left\lbrace -\frac{8}{h_s^2}\left( \frac{s - b_0}{b_1} \right)^{2/3} \right\rbrace \right]^{N_{3h} - 1}
>\end{aligned}
>$$
>
>**4. Numerical evaluation for $h_s = 9\text{ m}$, $t_p = 12\text{ s}$, and $s = 202.25\text{ MPa}$:**
>- For $s = 202.25\text{ MPa}$:
>
>$$c = \left( \frac{202.25 - 20.0}{0.25} \right)^{1/3} = (729)^{1/3} = 9.0\text{ m}$$
>
>- With $N_{3h} = 1250$:
>
>$$
>\begin{aligned}
>F_{S_{3h}}(202.25 \mid 9, 12) &= \left[ 1 - \exp\left\lbrace -\frac{8}{9^2}(729)^{2/3} \right\rbrace \right]^{1250} \\
>&= \left( 1 - e^{-8} \right)^{1250} \approx 0.6574
>\end{aligned}
>$$
>
>- Exceedance probability:
>
>$$P(S_{3h} > 202.25\text{ MPa} \mid h_s = 9\text{ m}, t_p = 12\text{ s}) = 1 - 0.6574 = 0.3426\text{ (or } 34.26\text{ percent} \text{)}$$
>
>(Note that because $s = 202.25\text{ MPa}$ in the cubic model and $s = 145\text{ MPa}$ in the linear model both correspond to the same physical crest height $c_{3h} = 9.0\text{ m}$, the probability transfer preserves the cumulative and exceedance probabilities at corresponding response levels, while stretching the upper tail of the stress distribution non-linearly.)



#### *e)* Assumption behind the usage of linear algebraic equation

> [!NOTE]
> **Question**
>
> For the sub-question a) and b), when this linear algebraic equation holds true, what condition should be met with? (Consider the exact system having dynamics)

> [!TIP]
> **Solution**
>
>When using a largest wave amplitude to get a response of a linear system, it does not consider the time dependance of the wave load. It is similar to a quasi-static analysis, where we can use the amplitude of the load to get the static response. 
>The linear dynamic system's natural frequency should be significantly larger than the major frequencies in the wave spectrum. This may require the structure to have relatively high stiffness.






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

> [!TIP]
> **Solution**
>
>By using the relationship that the variance of the process should equal to the area under spectrum, you will get
>
>$$S_0 = 0.5 [N^2/(rad/s)]$$

### *2)* 
> [!NOTE]
> **Question**
>
> Calculate the amplitude of the transfer function $|H(\omega)|$ of this system. Can calculate 10-20  values of $|H(\omega)|$ with respect to different $\omega$, and based on the given information, comment on the system behaviour.


> [!TIP]
> **Solution**
>
>The amplitude of the transfer function is found as
>
> $$|H(\omega)| =  \frac{1}{\sqrt{(k-m\omega^2)^2+c^2\omega^2}}$$
>
> ![](figs/Screenshot%202024-10-13%20at%2016.02.13.png)

The natural frequency of the system is 1.58 rad/s, which is in the range of the external excitation. So, the system may have large resonant motions.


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

> [!TIP]
> **Solution**
>
>The response spectrum is as follows:
>
>$$
>S_{YY}(\omega) = |H(\omega)|^2 S_{XX}(\omega) = \begin{cases} \dfrac{1}{(2.5-\omega^2)^2+0.158^2\omega^2}, & 1 < \omega < 2 \\
>0, & \text{else} \end{cases}
>$$
>
>![](figs/Screenshot%202024-10-13%20at%2016.07.16.png)
>
>The variance (0th spectral moment) is the area under the response spectrum $S_{YY}(\omega)$:
>- Using the asymptotic analytical formula over $(0,\infty)$ with $2S_0 = 1$:
>
>$$
>\begin{aligned}
>\sigma_Y^2 = m_{Y,0} &\approx 2S_0 \frac{\pi}{2kc} = \frac{\pi}{2 \times 2.5 \times 0.1581} = 3.97\text{ [m}^2\text{]} \\
>m_{Y,2} &\approx 2S_0 \frac{\pi}{2mc} = \frac{\pi}{2 \times 1 \times 0.1581} = 9.93\text{ [m}^2\text{/s}^2\text{]}
>\end{aligned}
>$$
>
>- Using the exact analytical integration over $\omega \in [1, 2]$:
>
>$$
>\begin{aligned}
>\sigma_Y^2 = m_{Y,0} &= F_0(2) - F_0(1) = 3.85\text{ [m}^2\text{]} \\
>m_{Y,2} &= F_2(2) - F_2(1) = 9.63\text{ [m}^2\text{/s}^2\text{]}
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

> [!TIP]
> **Solution**
>
>**1. Short-term extreme estimation (Rayleigh model):**
>From *3)*, we have $m_{Y,0} = \sigma_Y^2 \approx 3.97\text{ m}^2$ ($\sigma_Y \approx 1.99\text{ m}$) and $m_{Y,2} \approx 9.93\text{ m}^2/\text{s}^2$.
>Since $\omega$ is in $\text{rad/s}$, the expected zero-up-crossing period is:
>
>$$t_{m02} = 2\pi \sqrt{\frac{m_{Y,0}}{m_{Y,2}}} = 2\pi \sqrt{\frac{3.97}{9.93}} = \frac{2\pi}{\omega_0} \approx 3.97\text{ s}$$
>
>- For $T = 600\text{ s}$: $N_{600\text{s}} = \frac{600}{3.97} \approx 151\text{ cycles}$, and the characteristic largest response is:
>
>$$\tilde Y_{600\text{s}} = \sigma_Y \sqrt{2\ln N_{600\text{s}}} = 1.99 \sqrt{2\ln(151)} \approx 6.32\text{ m}$$
>
>- For $T = 3\text{ hours} = 10800\text{ s}$: $N_{3\text{h}} = \frac{10800}{3.97} \approx 2720\text{ cycles}$, and:
>
>$$\tilde Y_{3\text{h}} = \sigma_Y \sqrt{2\ln N_{3\text{h}}} = 1.99 \sqrt{2\ln(2720)} \approx 7.92\text{ m}$$
>
>The CDF of the short-term extreme over $N$ cycles is:
>
>$$F_{Y_{\max}}(y) = \left[ 1 - \exp\left(-\frac{y^2}{2\sigma_Y^2}\right) \right]^N$$


> [!TIP]
> **Solution**
>
>(==Optional==)
>**2. Comparison between Rayleigh and Rice distributions (calculating $\epsilon$ and $\alpha$):**
>- **Rice distribution** describes the exact probability distribution of local peaks (maxima) for a Gaussian process of *arbitrary* spectral bandwidth parameter $\epsilon \in [0, 1]$. It is a weighted combination of a Gaussian distribution (weight $\epsilon$) and a Rayleigh-like term (weight $\alpha = \sqrt{1-\epsilon^2}$):
>  - When $\epsilon \to 1$ ($\alpha \to 0$, broad-banded process), there are many high-frequency ripples riding on slower waves (including negative maxima), and the Rice distribution approaches a **standard Gaussian distribution**.
>  - When $\epsilon \to 0$ ($\alpha \to 1$, narrow-banded process), almost every zero-up-crossing corresponds to a single positive peak, and the Rice distribution reduces to the **Rayleigh distribution**.
>- **Numerical calculation of the bandwidth coefficients $\epsilon$ and $\alpha$ for $Y(t)$:**
>  Using the exact spectral moments over $\omega \in [1, 2]\text{ rad/s}$ from *3)* ($m_{Y,0} = 3.851\text{ m}^2$, $m_{Y,2} = 9.631\text{ m}^2/\text{s}^2$), the 4th-order spectral moment is:
>
>  $$
>  \begin{aligned}m_{Y,4} &= \int_1^2 \omega^4 S_{YY}(\omega)\thinspace d\omega\\
>  &= (2 - 1) + (2k - c^2)m_{Y,2} - k^2 m_{Y,0}\\
>  &= 1 + (5 - 0.025)(9.631) - 6.25(3.851)\\
>  &= 24.85\text{ [m}^2\text{/s}^4\text{]}\end{aligned}
>  $$
>
>  Hence, the **irregularity factor $\alpha$** and **spectral bandwidth parameter $\epsilon$** are:
>
>  $$\alpha = \frac{m_{Y,2}}{\sqrt{m_{Y,0}\thinspace m_{Y,4}}} = \frac{9.631}{\sqrt{3.851 \times 24.85}} = \frac{9.631}{9.782} \approx 0.9845$$
>
>  $$\epsilon = \sqrt{1 - \alpha^2} = \sqrt{1 - \frac{m_{Y,2}^2}{m_{Y,0}\thinspace m_{Y,4}}} = \sqrt{1 - 0.9845^2} \approx 0.175$$
>
>- **Quantitative difference compared to the Rayleigh distribution:**
>  **Rice PDF coefficients:** In the Rice PDF, the Gaussian component is scaled by $\epsilon \approx 0.175$ (and decays rapidly as $\exp(-\eta^2 / 0.061)$ for positive peaks), whereas the Rayleigh term is scaled by $\alpha = \sqrt{1-\epsilon^2} \approx 0.9845 \approx 1$. It is appropriate to take the process as narrow-banded here, and we can select Rayleigh distribution for modeling the crest height.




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

> [!TIP]
> **Solution**
>
>**1. Why $q = 0.63$ is used for the 1-year value:**
>Extreme threshold exceedances over time can be modeled as a homogeneous **Poisson counting process** with average annual occurrence rate $\lambda = \frac{1}{T_R}$. For a 1-year return period ($T_R = 1\text{ year}$), the expected number of occurrences in $T = 1\text{ year}$ is $\lambda T = 1$. The probability that **at least one** exceedance event occurs within a single year is:
>
>$$
>\begin{aligned}
>q_{1\text{yr}} &= P(K \geq 1) = 1 - P(K = 0) \\
>&= 1 - \frac{1^0 e^{-1}}{0!} = 1 - e^{-1} \approx 0.6321 \approx 0.63
>\end{aligned}
>$$
>
>(For larger return periods $T_R \gg 1$, $\lambda = 1/T_R$ is small, so $q = 1 - e^{-1/T_R} \approx \frac{1}{T_R}$, giving $q = 0.1, 0.01, 0.0001$ for $T_R = 10, 100, 10\thinspace000\text{ years}$.)
>
>**2. Calculation of extreme $H_s$ values for different $q$:**
>With $N_{\text{sec,yr}} = 2920 \times 0.472 = 1378.24$ sector sea states per year, solving $1 - F_{H_s}(h_q) = \frac{q}{2920\thinspace P_{\text{sec}}}$ gives:
>
>$$h_q = 3.23 \left[ -\ln\left( \frac{q}{1378.24} \right) \right]^{\frac{1}{1.75}}$$
>
>$$
>\begin{aligned}
>H_{s,0.63} &= 3.23 \left[ -\ln(4.571 \times 10^{-4}) \right]^{1/1.75} = \mathbf{10.36\text{ m}} \quad (1\text{-year}) \\
>H_{s,0.1} &= 3.23 \left[ -\ln(7.256 \times 10^{-5}) \right]^{1/1.75} = \mathbf{11.71\text{ m}} \quad (10\text{-year}) \\
>H_{s,0.01} &= 3.23 \left[ -\ln(7.256 \times 10^{-6}) \right]^{1/1.75} = \mathbf{13.26\text{ m}} \quad (100\text{-year}) \\
>H_{s,0.0001} &= 3.23 \left[ -\ln(7.256 \times 10^{-8}) \right]^{1/1.75} = \mathbf{16.01\text{ m}} \quad (10\thinspace000\text{-year})
>\end{aligned}
>$$


---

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

> [!TIP]
> **Solution**
>
>**Case A: 50-year return value from the Annual Maxima Gumbel distribution**
>Because $F_{U_{\text{1yr}}}(u)$ already represents the **annual maximum** ($N_{\text{yr}} = 1$), the 50-year return value corresponds directly to an annual non-exceedance probability of $F_{U_{\text{1yr}}}(u_{50\text{yr}}) = 1 - q = 1 - \frac{1}{50} = 0.98$:
>
>$$\exp\left\lbrace -\exp\left( -\frac{u_{50\text{yr}} - \mu_U}{\beta_U} \right) \right\rbrace = 0.98$$
>
>Taking the double natural logarithm to invert the Gumbel CDF:
>
>$$
>\begin{aligned}
>u_{50\text{yr}} &= \mu_U - \beta_U \ln\big( -\ln(1 - q) \big) \\
>&= 28.0 - 3.0 \ln\big( -\ln(0.98) \big) \\
>&= 28.0 - 3.0(-3.9019) = \mathbf{39.71\text{ m/s}}
>\end{aligned}
>$$
>
>**Case B: 50-year return value from the 1-Hour Maxima Weibull distribution**
>Because $F_{C_{\text{1h}}}(c)$ represents a **1-hour maximum**, there are $N_{\text{yr}} = 365 \times 24 = 8760$ one-hour events in a year. Over 50 years, the value $c_{50\text{yr}}$ is exceeded on average once in $50 \times 8760 = 438\thinspace000$ hours:
>
>$$
>\begin{aligned}
>1 - F_{C_{\text{1h}}}(c_{50\text{yr}}) &= \exp\left\lbrace -\left(\frac{c_{50\text{yr}}}{\alpha_C}\right)^{\beta_C} \right\rbrace \\
>&= \frac{0.02}{8760} = \frac{1}{438\thinspace000} \approx 2.2831 \times 10^{-6}
>\end{aligned}
>$$
>
>Solving for $c_{50\text{yr}}$:
>
>$$
>\begin{aligned}
>c_{50\text{yr}} &= \alpha_C \left[ -\ln\left( \frac{1}{438\thinspace000} \right) \right]^{\frac{1}{\beta_C}} \\
>&= 2.20 \left[ \ln(438\thinspace000) \right]^{\frac{1}{1.60}} = 2.20 \times (12.9899)^{0.625} = \mathbf{10.91\text{ m}}
>\end{aligned}
>$$
>
>**Summary of the difference:**
>- For an **annual maxima** distribution, we do **not** divide $q$ by the number of short-term intervals ($N_{\text{yr}} = 1$).
>- For a **short-term ($\Delta t$) maxima** distribution, we **must** scale the annual exceedance probability by the number of $\Delta t$ intervals per year ($q_{\Delta t} = q / N_{\text{yr}}$), such as $N_{\text{yr}} = 8760$ for 1-hour maxima or $N_{\text{yr}} = 2920$ for 3-hour maxima.


---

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

> [!TIP]
> **Solution**
>
>For $q = 0.01$ and $N_{\text{yr}} = 2920$, the target 3-hour exceedance probability and its negative logarithm are:
>
>$$p_{3h} = \frac{0.01}{2920} = 3.4247 \times 10^{-6}, \qquad -\ln(p_{3h}) = \ln(292\thinspace000) \approx 12.5845$$
>
>**1. Gumbel model prediction:**
>
>$$
>\begin{aligned}
>z_{100\text{yr}}^{\text{Gumbel}} &= \mu - \beta_G \ln\big(-\ln(1 - p_{3h})\big) \\
>&\approx 1.20 + 0.45 \times 12.5845 = \mathbf{6.86\text{ m}}
>\end{aligned}
>$$
>
>**2. 2-parameter Weibull model prediction:**
>
>$$
>\begin{aligned}
>z_{100\text{yr}}^{\text{W2}} &= \alpha_2 \big(-\ln(p_{3h})\big)^{\frac{1}{\beta_2}} \\
>&= 1.50 \times (12.5845)^{\frac{1}{1.40}} = 1.50 \times 6.0968 = \mathbf{9.15\text{ m}}
>\end{aligned}
>$$
>
>**3. 3-parameter Weibull model prediction:**
>
>$$
>\begin{aligned}
>z_{100\text{yr}}^{\text{W3}} &= \gamma + \alpha_3 \big(-\ln(p_{3h})\big)^{\frac{1}{\beta_3}} \\
>&= 0.30 + 1.20 \times (12.5845)^{\frac{1}{1.25}} = 0.30 + 1.20 \times 7.5855 = \mathbf{9.40\text{ m}}
>\end{aligned}
>$$
>
>**Comparison and physical discussion:**
>- The **Gumbel distribution** has an exponential upper tail ($\beta = 1$ behavior at infinity), which decays faster than a Weibull distribution with shape parameter $\beta < 1.5$, yielding the lowest estimate ($6.86\text{ m}$).
>- Between the **2-parameter and 3-parameter Weibull models**, introducing the location (shift) parameter $\gamma = 0.30\text{ m}$ allows the 3-parameter Weibull model to decouple the lower-tail threshold from the upper-tail curvature, resulting in a slightly smaller shape parameter ($\beta_3 = 1.25 < \beta_2 = 1.40$) and a heavier upper tail ($9.40\text{ m}$ vs. $9.15\text{ m}$).


---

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

> [!TIP]
> **Solution**
>
>**1. Probability distributions of $R_H = c_1 H_s$ and $R_U = c_2 U_c^3$ via variable transformation:**
>
>- **Wave response component $R_H = c_1 H_s$ ($k = 1$):**
>  The inverse transformation is $h = \frac{r_H}{c_1}$ with $\frac{dh}{dr_H} = \frac{1}{c_1}$. Thus:
>
>  $$
>  \begin{aligned}
>  F_{R_H}(r_H) &= P(c_1 H_s \leq r_H) = F_{H_s}\left(\frac{r_H}{c_1}\right) \\
>  &= 1 - \exp\left\lbrace -\left(\frac{r_H}{c_1 \alpha_H}\right)^{\beta_H} \right\rbrace, \qquad r_H \geq 0
>  \end{aligned}
>  $$
>
>  This is a 2-parameter Weibull distribution with:
>
>  $$\alpha_{R_H} = c_1 \alpha_H = 20 \times 3.0 = 60.0\text{ kN}, \qquad \beta_{R_H} = \beta_H = 1.50$$
>
>  Differentiating gives the PDF:
>
>  $$f_{R_H}(r_H) = \frac{\beta_{R_H}}{\alpha_{R_H}}\left(\frac{r_H}{\alpha_{R_H}}\right)^{\beta_{R_H}-1}\exp\left\lbrace -\left(\frac{r_H}{\alpha_{R_H}}\right)^{\beta_{R_H}} \right\rbrace$$
>
>- **Current response component $R_U = c_2 U_c^3$ ($k = 3$):**
>  The inverse transformation is $u = \left(\frac{r_U}{c_2}\right)^{1/3}$ with Jacobian $\frac{du}{dr_U} = \frac{1}{3c_2}\left(\frac{r_U}{c_2}\right)^{-2/3}$. Thus:
>
>  $$
>  \begin{aligned}
>  F_{R_U}(r_U) &= P(c_2 U_c^3 \leq r_U) = F_{U_c}\left(\left(\frac{r_U}{c_2}\right)^{1/3}\right) \\
>  &= 1 - \exp\left\lbrace -\left(\frac{r_U}{c_2 \alpha_U^3}\right)^{\frac{\beta_U}{3}} \right\rbrace, \qquad r_U \geq 0
>  \end{aligned}
>  $$
>
>  This is also a 2-parameter Weibull distribution, with transformed parameters:
>
>  $$\alpha_{R_U} = c_2 \alpha_U^3 = 150 \times (0.40)^3 = 9.60\text{ kN}, \qquad \beta_{R_U} = \frac{\beta_U}{3} = \frac{1.80}{3} = 0.60$$
>
>  The PDF is:
>
>  $$f_{R_U}(r_U) = \frac{\beta_{R_U}}{\alpha_{R_U}}\left(\frac{r_U}{\alpha_{R_U}}\right)^{\beta_{R_U}-1}\exp\left\lbrace -\left(\frac{r_U}{\alpha_{R_U}}\right)^{\beta_{R_U}} \right\rbrace$$
>
>  *(Insight: Because of the cubic term $U_c^3$, the Weibull shape parameter drops from $\beta_U = 1.80$ to $\beta_{R_U} = 0.60 < 1$, creating a very heavy-tailed distribution for the current load $R_U$!)*
>
>**2. Return values of $H_s$ and $U_c$ and evaluation of design combinations:**
>Using $N_{\text{yr}} = 2920$, we have $-\ln\left(\frac{0.10}{2920}\right) = \ln(29\thinspace200) \approx 10.2819$ for $10\text{-year}$ ($q = 0.10$), and $-\ln\left(\frac{0.01}{2920}\right) = \ln(292\thinspace000) \approx 12.5845$ for $100\text{-year}$ ($q = 0.01$):
>- **Wave height $H_s$ ($\alpha_H = 3.0\text{ m}, \beta_H = 1.50$):**
>
>  $$
>  \begin{aligned}
>  H_{s,10\text{yr}} &= 3.0 \times (10.2819)^{1/1.50} = \mathbf{14.19\text{ m}} \quad \Longrightarrow \quad R_{H,10\text{yr}} = 20(14.19) = 283.8\text{ kN} \\
>  H_{s,100\text{yr}} &= 3.0 \times (12.5845)^{1/1.50} = \mathbf{16.24\text{ m}} \quad \Longrightarrow \quad R_{H,100\text{yr}} = 20(16.24) = 324.8\text{ kN}
>  \end{aligned}
>  $$
>
>- **Current speed $U_c$ ($\alpha_U = 0.40\text{ m/s}, \beta_U = 1.80$):**
>
>  $$
>  \begin{aligned}
>  U_{c,10\text{yr}} &= 0.40 \times (10.2819)^{1/1.80} = \mathbf{1.462\text{ m/s}} \quad \Longrightarrow \quad R_{U,10\text{yr}} = 150(1.462)^3 = 468.7\text{ kN} \\
>  U_{c,100\text{yr}} &= 0.40 \times (12.5845)^{1/1.80} = \mathbf{1.637\text{ m/s}} \quad \Longrightarrow \quad R_{U,100\text{yr}} = 150(1.637)^3 = 658.1\text{ kN}
>  \end{aligned}
>  $$
>
>**Evaluating the three combinations $R = c_1 H_s + c_2 U_c^3$:**
>
>| Design Combination | $H_s$ $[\text{m}]$ | $U_c$ $[\text{m/s}]$ | Wave Load $c_1 H_s$ $[\text{kN}]$ | Current Load $c_2 U_c^3$ $[\text{kN}]$ | **Total Response $R$ $[\text{kN}]$** |
>| :--- | :---: | :---: | :---: | :---: | :---: |
>| **Combo 1 ($100\text{-yr } H_s + 10\text{-yr } U_c$)** | $16.24$ | $1.462$ | $324.8$ | $468.7$ | **$793.5\text{ kN}$** |
>| **Combo 2 ($10\text{-yr } H_s + 100\text{-yr } U_c$)** | $14.19$ | $1.637$ | $283.8$ | $658.1$ | **$941.9\text{ kN}$** |
>| **Combo 3 ($100\text{-yr } H_s + 100\text{-yr } U_c$)** | $16.24$ | $1.637$ | $324.8$ | $658.1$ | **$982.9\text{ kN}$** |
>
>**Discussion of the effects of different combinations:**
>1. **Effect of cubic nonlinearity ($U_c^3$) vs. linear term ($H_s$):** Going from the $10\text{-year}$ to the $100\text{-year}$ return period increases $H_s$ by $14.4$% (adding $+41.0\text{ kN}$) and increases $U_c$ by only $12.0$%. However, because the current term is **cubic** ($U_c^3$, corresponding to a heavy-tailed Weibull shape parameter $\beta_{R_U} = 0.60$), a $12.0$% increase in $U_c$ causes a **$40.4$% jump** in current load ($+189.4\text{ kN}$).
>2. **Governing design combination:** Consequently, **Combo 2 ($10\text{-yr } H_s + 100\text{-yr } U_c = 941.9\text{ kN}$)** produces a significantly larger response than **Combo 1 ($100\text{-yr } H_s + 10\text{-yr } U_c = 793.5\text{ kN}$)**. This demonstrates why offshore guidelines require checking both wave-dominated and current-dominated combinations: for structures with strong nonlinear current sensitivity, the $100\text{-year}$ current with $10\text{-year}$ wave governs the design, while assuming simultaneous $100\text{-year}$ peaks (**Combo 3**, $982.9\text{ kN}$) is overly conservative if $H_s$ and $U_c$ are not fully correlated.

