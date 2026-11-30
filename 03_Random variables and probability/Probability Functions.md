---
#  Examples of probability models


We have dual types of probabilistic models that are mainly used:
- <span style="color:rgb(0, 176, 80)">Models with physical basis</span>
- <span style="color:rgb(0, 176, 80)">Purely empirical models</span>


Distribution of one variable, in the order used below:
- <span style="color:rgb(112, 48, 160)">Poisson distribution</span> — counts of events in a fixed interval
- <span style="color:rgb(112, 48, 160)">Continuous uniform distribution</span> — equal probability on an interval
- <span style="color:rgb(112, 48, 160)">Exponential distribution</span> — waiting time until the next event
- <span style="color:rgb(112, 48, 160)">Gaussian distribution</span> — the basic model for a sum of many small contributions, including linear wave elevation
- <span style="color:rgb(112, 48, 160)">Lognormal distribution</span> — a positive variable whose logarithm is Gaussian, used for $T_p$ given $H_s$
- <span style="color:rgb(112, 48, 160)">Rayleigh distribution</span> — crest height and wave height in a narrow-banded Gaussian sea
- <span style="color:rgb(112, 48, 160)">Distributions for extremes and for environmental variables</span> — Gumbel, two-parameter Weibull, three-parameter Weibull, and the generalized extreme value $GEV$ distribution
- <span style="color:rgb(112, 48, 160)">Generalized lambda distribution (GLD)</span> — a four-parameter empirical model that can follow a wide range of skewness and tail weight


---
## Moments used for every distribution below

The definitions are those in [[Random Variables#3. Characteristics of random variables]]. For a continuous variable with density $f_X(x)$,

$$
\mu_X^{(n)} = E[X^n] = \int_{-\infty}^{+\infty} x^n f_X(x)\thinspace dx
$$

$$
E[X] = \mu_X, \qquad
\mathop{\mathrm{Var}}\nolimits[X] = \sigma_X^2 = E[(X-\mu_X)^2]
$$

$$
\gamma_1 = \frac{E[(X-\mu_X)^3]}{\sigma_X^3}, \qquad
\gamma_2 = \frac{E[(X-\mu_X)^4]}{\sigma_X^4}
$$

$\gamma_1$ is the coefficient of skewness. $\gamma_1 = 0$ for a symmetric distribution, $\gamma_1 > 0$ when the right tail is the longer one, and $\gamma_1 < 0$ when the left tail is the longer one. $\gamma_2$ is the coefficient of kurtosis. The normal distribution has $\gamma_2 = 3$. Several programs report the excess kurtosis $\gamma_2 - 3$ instead, which is $0$ for a normal distribution.

A shift of the variable, $Y = X + c$, leaves $\sigma$, $\gamma_1$ and $\gamma_2$ unchanged and moves the mean by $c$. A change of scale, $Y = cX$ with $c > 0$, multiplies the mean by $c$ and the variance by $c^2$, and leaves $\gamma_1$ and $\gamma_2$ unchanged. This is why, for the Weibull and GEV families, skewness and kurtosis depend on the shape parameter alone.

Several moment formulas use the gamma function

$$
\Gamma(z) = \int_0^{\infty} t^{z-1} e^{-t}\thinspace dt, \quad z > 0
$$

with $\Gamma(1) = 1$, $\Gamma(1/2) = \sqrt{\pi}$ and $\Gamma(z+1) = z\thinspace\Gamma(z)$. For a positive integer, $\Gamma(n+1) = n!$.


---
## Poisson distribution (one type of discretized distribution)

[Poisson distribution - Wikipedia](https://en.wikipedia.org/wiki/Poisson_distribution)

The Poisson distribution models the probability of the <ins>number of times</ins> an event occurs in a <ins>fixed interval of time or space</ins>, when events occur independently and at a constant average rate.

Typical uses in this course are the number of storms, the number of overflow floods, or the number of times a high threshold is crossed during a year or during a 3-hour sea state. If events form a Poisson process with average rate $\nu$ per unit time, the count in an interval of length $T$ is Poisson with

$$
\lambda = \nu T
$$

The waiting time between successive events is then exponential with mean $1/\nu$. That link is the reason the exponential distribution is introduced next.

A discrete random variable $X \in \lbrace0, 1, 2, \ldots\rbrace$ follows a Poisson distribution with parameter $\lambda > 0$ when its probability mass function is

$$
P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}, \qquad k = 0, 1, 2, \ldots
$$

$\lambda$ is the average number of events per interval. $e$ is Euler's number ($e = 2.71828\ldots$). $k!$ is the factorial of $k$, with $0! = 1$.

The cumulative probability is the partial sum

$$
F_X(k) = P(X \le k) = \sum_{i=0}^{\lfloor k \rfloor} \frac{\lambda^i e^{-\lambda}}{i!}
$$

There is no simpler closed form. The probability of at least one event is the quantity used for return-period arguments:

$$
P(X \ge 1) = 1 - P(X = 0) = 1 - e^{-\lambda}
$$

For a rare event, $\lambda$ is small and $1 - e^{-\lambda} \approx \lambda$.

> [!NOTE]
> **Properties**
>
> All cumulants of a Poisson variable are equal to $\lambda$. The first four moment summaries are therefore
>
> $$E[X] = \lambda, \qquad \mathop{\mathrm{Var}}\nolimits[X] = \lambda$$
>
> $$\gamma_1 = \lambda^{-1/2}, \qquad \gamma_2 = 3 + \frac{1}{\lambda}$$
>
> Mean and variance are the same number. The distribution is always right-skewed. The skewness and the excess kurtosis $1/\lambda$ both decrease as $\lambda$ grows, and a Poisson variable with a large $\lambda$ is close to a normal variable with the same mean and variance.
>
> The probability generating function is $E[t^X] = \exp(\lambda(t-1))$.

> [!NOTE]
> **Example**
>
> On a particular river, overflow floods occur once every 100 years on average. Calculate the probability of $k = 0, 1, 2, 3, 4, 5$ or $6$ overflow floods in a 100-year interval, assuming the Poisson model is appropriate.
>
> The interval is 100 years, and one overflow flood per 100 years on average means $\lambda = 1$.
>
> $$P(k \hspace{0.28em}\textrm{overflow floods in 100 years}) = \frac{\lambda^k e^{-\lambda}}{k!} = \frac{e^{-1}}{k!}$$
>
> $$P(k=0) = e^{-1} \approx 0.3679$$
>
> $$P(k=1) = e^{-1} \approx 0.3679$$
>
> $$P(k=2) = e^{-1}/2 \approx 0.1839$$
>
> $$P(k=3) = e^{-1}/6 \approx 0.0613$$
>
> $$P(k=4) = e^{-1}/24 \approx 0.0153$$
>
> $$P(k=5) = e^{-1}/120 \approx 0.0031$$
>
> $$P(k=6) = e^{-1}/720 \approx 0.0005$$
>
> Most 100-year intervals contain no flood or one flood. The probability of three or more is about $0.080$.

> [!NOTE]
> **Example**
>
> $H_{1y}$ represents the wave height that occurs once every year on average.
>
> $$P(0 \hspace{0.28em}\textrm{events of}\hspace{0.28em} H_{1y} \hspace{0.28em}\textrm{in 1 year}) = e^{-1} \approx 0.3679; \hspace{0.28em}\hspace{0.28em} (\lambda = 1,\hspace{0.28em} k=0)$$
>
> If an event occurs on average once per interval, and the count follows a Poisson distribution, then
>
> $$P(0 \hspace{0.28em}\textrm{events in the interval}) = e^{-1} \approx 0.3679$$
>
> $$P(\textrm{at least one event in the interval}) = 1 - e^{-1} \approx 0.6321$$
>
> $H_{100y}$ represents the wave height that occurs once every 100 years on average.
>
> $$P(0 \hspace{0.28em}\textrm{events of}\hspace{0.28em} H_{100y} \hspace{0.28em}\textrm{in 1 year}) = e^{-0.01} \approx 0.9900; \hspace{0.28em}\hspace{0.28em} \left(\lambda = \frac{1}{100},\hspace{0.28em} k=0\right)$$
>
> $$P(\textrm{at least one } H_{100y} \textrm{ in 1 year}) = 1 - e^{-0.01} \approx 0.00995 \approx 0.01$$

> [!IMPORTANT]
> **Important**
>
>- The annual probability of the 1-year wave is $1 - e^{-1} \approx 0.63$.
>- The annual probability of the 10-year wave is $1 - e^{-0.1} \approx 0.095$, often rounded to $0.1$ in design checks.
>- The annual probability of the 100-year wave is $1 - e^{-0.01} \approx 0.01$.
>
> The value $0.63$ is the probability of at least one event in an interval that contains one event on average. It is the non-exceedance level used later when a 1-year return value is read from an annual-maximum distribution.


---
## Continuous uniform distribution

The continuous uniform distribution is one of the simplest continuous distributions. Its density is flat, so every sub-interval of the same length inside $[a, b]$ has the same probability.

The density is

$$
f_X(x) =
\begin{cases}
\dfrac{1}{b-a}, & a \le x \le b \\
[6pt]
0, & x < a \hspace{0.28em}\textrm{ or }\hspace{0.28em} x > b
\end{cases}
$$

with $b > a$. The two parameters are the endpoints. Their average fixes the mean, and the length $b - a$ fixes the spread.

This model is the distribution of a probability $U = F_X(X)$ when $F_X$ is the true cumulative distribution function of a continuous variable. Drawing $U$ from $\mathrm{Uniform}(0,1)$ and setting $X = F_X^{-1}(U)$ is the basic step of the Monte Carlo method used later in the course.

> [!NOTE]
> **Question**
>
> Derive the following quantities before reading the properties box.
> - Cumulative distribution function $F_X(x)$
> - Expected value $E[X]$
> - Variance $\mathop{\mathrm{Var}}\nolimits[X]$

> [!NOTE]
> **Properties**
>
> Integrating the density from the left endpoint gives
>
> $$
> F_X(x) =
> \begin{cases}
> 0, & x < a \\
> \dfrac{x-a}{b-a}, & a \le x \le b \\
> 1, & x > b
> \end{cases}
> $$
>
> The raw moments about zero follow by direct integration. The mean, variance and shape coefficients are
>
> $$E[X] = \frac{a+b}{2}$$
>
> $$\mathop{\mathrm{Var}}\nolimits[X] = \frac{(b-a)^2}{12}, \qquad \sigma_X = \frac{b-a}{\sqrt{12}}$$
>
> $$\gamma_1 = 0, \qquad \gamma_2 = \frac{9}{5} = 1.8$$
>
> The distribution is symmetric about $(a+b)/2$, so every odd central moment is zero. Its kurtosis $1.8$ is smaller than the normal value $3$: the uniform density stops abruptly at $a$ and $b$ and has no tails.
>
> The quantile at non-exceedance probability $p$ is $x_p = a + (b-a)p$.


---
## Exponential distribution

[Exponential distribution - Wikipedia](https://en.wikipedia.org/wiki/Exponential_distribution)

The exponential distribution is the distribution of a waiting time: the time from now until the next Poisson event, or the distance from a threshold up to the next exceedance when exceedances occur at a constant rate.

In the parameterization used in the assignments,

$$
F_X(x) = 1 - \exp\left\lbrace-\frac{x}{\lambda}\right\rbrace, \qquad x \ge 0
$$

$$
f_X(x) = \frac{1}{\lambda}\exp\left\lbrace-\frac{x}{\lambda}\right\rbrace, \qquad x \ge 0
$$

with scale $\lambda > 0$. The support starts at $0$. The density is highest at the origin and decreases at a constant relative rate.

The same distribution is the Weibull distribution with shape $k = 1$ and scale $\lambda$. It is also the Gumbel distribution after the transformation $X = \exp(-(Y-\mu)/\beta)$, which is why the exponential model appears inside the derivation of extreme-value distributions.

The memoryless property is special to this distribution. For every $s > 0$ and $t > 0$,

$$
P(X > s + t \mid X > s) = P(X > t)
$$

The time already waited gives no information about the remaining wait.

> [!NOTE]
> **Properties**
>
> The raw moments are
>
> $$E[X^n] = n!\thinspace\lambda^n, \qquad n = 1, 2, 3, \ldots$$
>
> $$E[X] = \lambda, \qquad \mathop{\mathrm{Var}}\nolimits[X] = \lambda^2$$
>
> The coefficient of variation is $\sigma_X / \mu_X = 1$, for every $\lambda$.
>
> $$\gamma_1 = 2, \qquad \gamma_2 = 9$$
>
> Both shape coefficients are constants. A sample whose sample skewness is far from $2$, or whose sample coefficient of variation is far from $1$, is poorly described by an exponential model. The quantile is $x_p = -\lambda \ln(1-p)$.


---
## Normal (Gaussian) distribution

[Normal distribution - Wikipedia](https://en.wikipedia.org/wiki/Normal_distribution)

The normal distribution, also called the Gaussian distribution, is the reference model for a variable that is a sum of many small, weakly dependent contributions. Linear irregular wave elevation at a fixed point is modelled as Gaussian for this reason: it is a sum of many independent harmonic components, and none of them dominates.

Examples of the density and the cumulative distribution function:

![](Figs/PDFex_Gaussian.png)
![](Figs/CDFex_gaussian.png)

The density on $-\infty < x < \infty$ is

$$
f_X(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\left\lbrace-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2\right\rbrace
$$

$\mu$ is the mean and $\sigma > 0$ is the standard deviation. The density is symmetric about $\mu$, unimodal, and the points of inflection lie at $\mu \pm \sigma$.

The cumulative distribution function has no elementary expression. It is written through the standard normal distribution function $\Phi$,

$$
F_X(x) = \Phi\left(\frac{x-\mu}{\sigma}\right), \qquad
\Phi(z) = \int_{-\infty}^{z} \frac{1}{\sqrt{2\pi}} \exp\left\lbrace-\frac{t^2}{2}\right\rbrace dt
$$

Numerical values of $\Phi$ are read from a standard normal table or from a software function.

> [!NOTE]
> **Properties**
>
> For $X \sim N(\mu, \sigma^2)$,
>
> $$E[X] = \mu, \qquad \mathop{\mathrm{Var}}\nolimits[X] = \sigma^2$$
>
> $$\gamma_1 = 0, \qquad \gamma_2 = 3$$
>
> Every odd central moment is zero. The first two even central moments are $\sigma^2$ and $3\sigma^4$.
>
> A linear function of a normal variable is normal. If $X \sim N(\mu, \sigma^2)$ and $a, b$ are constants with $a \ne 0$, then $aX + b \sim N(a\mu + b,\thinspace a^2\sigma^2)$. Independent normal variables add to a normal variable, with means added and variances added.

*Standard normal distribution.*
The standardized variable

$$
Z = \frac{X - E[X]}{\sqrt{\mathop{\mathrm{Var}}\nolimits[X]}} = \frac{X - \mu}{\sigma}
$$

satisfies $Z \sim N(0, 1)$. Standardization removes the units. Probabilities are then read from one table, and the same transformation is the first step when a normal model is plotted on probability paper.

About $0.683$ of the probability lies in $[\mu-\sigma,\thinspace \mu+\sigma]$, about $0.954$ lies in $[\mu-2\sigma,\thinspace \mu+2\sigma]$, and about $0.997$ lies in $[\mu-3\sigma,\thinspace \mu+3\sigma]$. A Gaussian model for wave elevation therefore places a very small probability many standard deviations out in the tail. Short-term crest statistics later replace that tail by a Rayleigh model for the peaks, because the peak of a narrow-banded Gaussian process is a different variable from the process itself.


---
## Lognormal distribution

[Lognormal distribution - Wikipedia](https://en.wikipedia.org/wiki/Log-normal_distribution)

A variable $Y$ is lognormal when its natural logarithm is normal. Set $Z = \ln Y$ and let $Z \sim N(\mu_Z, \sigma_Z^2)$. Then $Y = e^Z$ takes values on $(0, \infty)$ only. The distribution is used for positive quantities that are built as a product of many factors, and in this course for the conditional distribution of the peak period $T_p$ given $H_s$.

The density of $Z$ is

$$
f_Z(z) = \frac{1}{\sigma_Z\sqrt{2\pi}} \exp\left\lbrace-\frac{1}{2}\left(\frac{z-\mu_Z}{\sigma_Z}\right)^2\right\rbrace
$$

Changing variables with $z = \ln y$ and $dz/dy = 1/y$ gives the density of $Y$, for $y > 0$,

$$
f_Y(y) = \frac{1}{y\thinspace\sigma_Z\sqrt{2\pi}} \exp\left\lbrace-\frac{1}{2}\left(\frac{\ln y - \mu_Z}{\sigma_Z}\right)^2\right\rbrace
$$

The factor $1/y$ is required by the change of variables. The cumulative distribution function is

$$
F_Y(y) = \Phi\left(\frac{\ln y - \mu_Z}{\sigma_Z}\right), \qquad y > 0
$$

$\mu_Z$ is the mean of $\ln Y$, which is also the logarithm of the median of $Y$. $\sigma_Z > 0$ is the standard deviation of $\ln Y$. It fixes the skewness. A larger $\sigma_Z$ produces a heavier right tail.

The median, the mode and the mean sit in that order:

$$
\mathrm{mode}(Y) = \exp(\mu_Z - \sigma_Z^2), \qquad
\mathrm{median}(Y) = \exp(\mu_Z), \qquad
E[Y] = \exp\left(\mu_Z + \tfrac{1}{2}\sigma_Z^2\right)
$$

> [!NOTE]
> **Properties**
>
> The raw moments have the closed form
>
> $$E[Y^n] = \exp\left(n\mu_Z + \tfrac{1}{2} n^2 \sigma_Z^2\right)$$
>
> $$E[Y] = \exp\left(\mu_Z + \tfrac{1}{2}\sigma_Z^2\right)$$
>
> $$\mathop{\mathrm{Var}}\nolimits[Y] = \left(e^{\sigma_Z^2} - 1\right) \exp\left(2\mu_Z + \sigma_Z^2\right)$$
>
> The coefficient of variation depends only on $\sigma_Z$:
>
> $$\delta_Y = \frac{\sigma_Y}{\mu_Y} = \sqrt{e^{\sigma_Z^2} - 1}$$
>
> $$\gamma_1 = \left(e^{\sigma_Z^2} + 2\right)\sqrt{e^{\sigma_Z^2} - 1}$$
>
> $$\gamma_2 = e^{4\sigma_Z^2} + 2e^{3\sigma_Z^2} + 3e^{2\sigma_Z^2} - 3$$
>
> Both $\gamma_1$ and $\gamma_2$ are functions of $\sigma_Z$ alone, and both are larger than the normal values $0$ and $3$. As $\sigma_Z \to 0$ the distribution approaches a normal distribution and $(\gamma_1, \gamma_2) \to (0, 3)$.

The relations used when the mean and variance of $Y$ are known, and the parameters of $Z = \ln Y$ are required, are

$$
\mu_Z = \ln \left[ \frac{\mu_Y^2}{\sqrt{\sigma_Y^2 + \mu_Y^2}} \right]
= \ln \mu_Y - \tfrac{1}{2}\ln\left(1 + \delta_Y^2\right)
$$

$$
\sigma_Z^2 = \ln \left[ \frac{\sigma_Y^2 + \mu_Y^2}{\mu_Y^2} \right]
= \ln\left(1 + \delta_Y^2\right)
$$

> [!IMPORTANT]
> **Important**
>
> In the joint environmental model of [[Random Variables#Two independent distribution]], $T_p$ given $H_s$ is lognormal, with $\mu_Z$ and $\sigma_Z$ written as functions of $H_s$. The marginal distribution of the mean wind speed $U_w$ in that same model is a two-parameter Weibull distribution, treated below.


---
## Rayleigh distribution

[Rayleigh distribution - Wikipedia](https://en.wikipedia.org/wiki/Rayleigh_distribution)

For a narrow-banded Gaussian wave process, the crest height from one zero-up-crossing to the next follows a Rayleigh distribution. The same distribution is the model for the individual wave height in that sea state. The derivation is given in [[Short-term Statistics]]. The distribution is recorded here so that its moments sit with the other models, and so that it can be recognised as a Weibull distribution with shape $2$.

Let $\sigma_Z$ be the standard deviation of the wave elevation. The crest height $C$ has

$$
f_C(c) = \frac{c}{\sigma_Z^2} \exp\left\lbrace-\frac{c^2}{2\sigma_Z^2}\right\rbrace, \qquad c \ge 0
$$

$$
F_C(c) = 1 - \exp\left\lbrace-\frac{c^2}{2\sigma_Z^2}\right\rbrace
$$

The single parameter $\sigma_Z > 0$ is the scale of the sea state. For a sea state with significant wave height $H_s$, the linear Gaussian model uses $\sigma_Z = H_s/4$.

An equivalent writing, used for the wave height $H$ in the transformation exercises, is

$$
F_H(h) = 1 - \exp\left\lbrace-\left(\frac{h}{s}\right)^2\right\rbrace, \qquad h \ge 0
$$

The two parameterizations describe the same family. Matching the exponents gives $s = \sigma_Z\sqrt{2}$.

> [!NOTE]
> **Properties**
>
> With the crest parameterization,
>
> $$E[C] = \sigma_Z \sqrt{\frac{\pi}{2}} \approx 1.253\thinspace\sigma_Z$$
>
> $$\mathop{\mathrm{Var}}\nolimits[C] = \sigma_Z^2 \frac{4-\pi}{2} \approx 0.429\thinspace\sigma_Z^2$$
>
> With the scale $s$,
>
> $$
> E[H] = s\thinspace\frac{\sqrt{\pi}}{2} \approx 0.886\thinspace s, \qquad
> \mathop{\mathrm{Var}}\nolimits[H] = s^2\left(1 - \frac{\pi}{4}\right) \approx 0.215\thinspace s^2
> $$
>
> The shape coefficients are the same in both parameterizations:
>
> $$\gamma_1 = \frac{2\sqrt{\pi}\thinspace(\pi - 3)}{(4-\pi)^{3/2}} \approx 0.631$$
>
> $$\gamma_2 = \frac{32 - 3\pi^2}{(4-\pi)^2} \approx 3.245$$
>
> The coefficient of variation is $\sqrt{(4-\pi)/\pi} \approx 0.523$. The quantile of crest height at non-exceedance probability $p$ is
>
> $$c_p = \sigma_Z \sqrt{-2\ln(1-p)}$$

> [!IMPORTANT]
> **Important**
>
> The Rayleigh distribution is the two-parameter Weibull distribution with shape $k = 2$ and scale $\lambda = s = \sigma_Z\sqrt{2}$. Its raw moments can therefore be computed from the Weibull formula $E[C^n] = (\sigma_Z\sqrt{2})^n \Gamma(1 + n/2)$.


---
## Gumbel distribution

[Gumbel distribution - Wikipedia](https://en.wikipedia.org/wiki/Gumbel_distribution)

The Gumbel distribution is the distribution of the largest value in a large sample, when the parent distribution has a light, unbounded upper tail of exponential type. Annual maxima of $H_s$, and the largest crest in a 3-hour sea state, are often fitted by a Gumbel model. It is the member $\xi = 0$ of the generalized extreme value distribution introduced later.

![](Figs/PDFex_Gumbel.png)

![](Figs/CDFex_Gumbel.png)

For the maximum, the cumulative distribution function and the density on $-\infty < x < \infty$ are

$$
F_X(x) = \exp\left\lbrace -\exp\left\lbrace-\frac{x-\mu}{\beta}\right\rbrace \right\rbrace
$$

$$
f_X(x) = \frac{1}{\beta}
\exp\left\lbrace-\frac{x-\mu}{\beta}\right\rbrace
\exp\left\lbrace -\exp\left\lbrace-\frac{x-\mu}{\beta}\right\rbrace \right\rbrace
$$

$\mu$ is a location parameter and $\beta > 0$ is a scale parameter. $\mu$ is the mode of the density. It is also the $e^{-1} \approx 0.3679$ quantile, because $F_X(\mu) = e^{-1}$. The scale $\beta$ is proportional to the standard deviation and is a different quantity from $\sigma_X$.

The quantile at non-exceedance probability $p$ is

$$
x_p = \mu - \beta \ln(-\ln p)
$$

For an annual-maximum model, the $T$-year return level is this quantile at $p = 1 - 1/T$. The 1-year level of an annual-maximum distribution corresponds to $p = 1 - e^{-1} \approx 0.632$, which is the same $0.63$ obtained from the Poisson argument above, and at that level $x_{0.632} = \mu$.

> [!NOTE]
> **Properties**
>
> Let $\gamma_E \approx 0.57721566$ be the Euler–Mascheroni constant, and let $\zeta(3) \approx 1.2020569$ be the Riemann zeta value at $3$. Then
>
> $$E[X] = \mu + \gamma_E\thinspace\beta \approx \mu + 0.57722\thinspace\beta$$
>
> $$
> \mathop{\mathrm{Var}}\nolimits[X] = \frac{\pi^2}{6}\beta^2, \qquad
> \sigma_X = \frac{\pi}{\sqrt{6}}\thinspace\beta \approx 1.28255\thinspace\beta
> $$
>
> $$\gamma_1 = \frac{12\sqrt{6}\thinspace\zeta(3)}{\pi^3} \approx 1.13955$$
>
> $$\gamma_2 = \frac{27}{5} = 5.4$$
>
> Skewness and kurtosis are constants. A Gumbel fit cannot adapt to a sample whose skewness is far from $1.14$. The median is $\mu - \beta\ln(\ln 2) \approx \mu + 0.36651\thinspace\beta$, which lies between the mode $\mu$ and the mean.
>
> Method of moments therefore uses the two equations
>
> $$\beta = \frac{\sigma_X}{1.28255}, \qquad \mu = E[X] - 0.57722\thinspace\beta$$
>
> with the sample standard deviation and the sample mean in place of $\sigma_X$ and $E[X]$.

The distribution of a minimum has the reflected tail. If $X$ is a Gumbel variable for minima, with location $\mu$ and scale $\beta > 0$,

$$
F_X(x) = 1 - \exp\left\lbrace -\exp\left\lbrace\frac{x-\mu}{\beta}\right\rbrace \right\rbrace
$$

The variance and the kurtosis are unchanged. The mean becomes $\mu - \gamma_E\beta$, and the skewness changes sign to $\gamma_1 \approx -1.13955$. The transformation exercises in the assignments ask for the relation between the maximum form and the minimum form.

> [!IMPORTANT]
> **Important**
>
> The Gumbel model is appropriate for maxima of a variable whose upper tail is of exponential type, such as a normal, a lognormal or an exponential parent. If the parent tail is heavier or lighter, the shape parameter of the GEV distribution below is the quantity that records that difference. The two-parameter and three-parameter Weibull models describe the long-term distribution of $H_s$ or of wind speed. The Gumbel and GEV models describe the maximum of a sample.


---
## Weibull distribution (2 parameter)

[Weibull distribution - Wikipedia](https://en.wikipedia.org/wiki/Weibull_distribution)

The two-parameter Weibull distribution is a model for a non-negative variable. In offshore applications it is the usual marginal distribution of the mean wind speed $U_w$, and a common marginal distribution of the significant wave height $H_s$.

The density and the cumulative distribution function, for $x \ge 0$, are

$$
f_X(x;\thinspace k, \lambda) = \frac{k}{\lambda}\left(\frac{x}{\lambda}\right)^{k-1} \exp\left\lbrace-\left(\frac{x}{\lambda}\right)^k\right\rbrace
$$

$$
F_X(x;\thinspace k, \lambda) = 1 - \exp\left\lbrace-\left(\frac{x}{\lambda}\right)^k\right\rbrace
$$

![](Figs/PDFex_weibull2.png)

![](Figs/CDFex_weibull2.png)

$k > 0$ is the shape parameter and $\lambda > 0$ is the scale parameter. The scale $\lambda$ is the $1 - e^{-1} \approx 0.632$ quantile: $F_X(\lambda) = 1 - e^{-1}$. The shape controls the skewness and the weight of the right tail.

- When $0 < k < 1$, the density decreases from a singularity at $x = 0$, and the right tail is heavier than the exponential tail.
- When $k = 1$, the distribution is exponential with mean $\lambda$.
- When $k = 2$, the distribution is Rayleigh with scale $s = \lambda$.
- When $k$ is near $3.6$, the skewness is near $0$ and the density is close to symmetric.
- When $k > 3.6$, the skewness is negative.

The quantile at non-exceedance probability $p$ is

$$
x_p = \lambda \left[-\ln(1-p)\right]^{1/k}
$$

> [!NOTE]
> **Properties**
>
> The raw moments are
>
> $$E[X^n] = \lambda^n \thinspace\Gamma\negthinspace\left(1 + \frac{n}{k}\right), \qquad n > -k$$
>
> Write $\Gamma_n = \Gamma(1 + n/k)$. Then
>
> $$E[X] = \lambda\thinspace\Gamma_1$$
>
> $$\mathop{\mathrm{Var}}\nolimits[X] = \lambda^2\left(\Gamma_2 - \Gamma_1^2\right)$$
>
> The coefficient of variation, the skewness and the kurtosis depend only on $k$:
>
> $$\delta_X = \frac{\sigma_X}{\mu_X} = \sqrt{\frac{\Gamma_2}{\Gamma_1^2} - 1}$$
>
> $$\gamma_1 = \frac{\Gamma_3 - 3\Gamma_1\Gamma_2 + 2\Gamma_1^3}{\left(\Gamma_2 - \Gamma_1^2\right)^{3/2}}$$
>
> $$\gamma_2 = \frac{\Gamma_4 - 4\Gamma_1\Gamma_3 + 6\Gamma_1^2\Gamma_2 - 3\Gamma_1^4}{\left(\Gamma_2 - \Gamma_1^2\right)^{2}}$$
>
> Method of moments uses this fact in two steps. The sample coefficient of variation determines $k$, because $\delta_X$ is a function of $k$ alone. The sample mean then determines the scale through $\lambda = E[X] / \Gamma(1 + 1/k)$.

> [!IMPORTANT]
> **Important**
>
> The inference notes and the assignments write the same cumulative distribution function as
>
> $$F_X(x) = 1 - \exp\left\lbrace-\left(\frac{x}{\alpha}\right)^{\beta}\right\rbrace, \qquad x \ge 0$$
>
> with scale $\alpha$ and shape $\beta$. That is this model with $\lambda = \alpha$ and $k = \beta$. The moment equations used to fit $H_s$,
>
> $$
> \bar{h} = \alpha\thinspace\Gamma\negthinspace\left(1+\frac{1}{\beta}\right), \qquad
> s_H^2 = \alpha^2\left\lbrace\Gamma\negthinspace\left(1+\frac{2}{\beta}\right) - \left[\Gamma\negthinspace\left(1+\frac{1}{\beta}\right)\right]^2\right\rbrace
> $$
>
> are the mean and variance above.
>
> In the joint wind–wave model, the symbols are swapped relative to that writing: $\alpha_u$ is the shape and $\beta_u$ is the scale of $U_w$. Read the exponent to see which symbol is the shape. The shape is the power on $(x/\mathrm{scale})$.

> [!NOTE]
> **Example**
>
> A two-parameter Weibull fit of sector $H_s$ with scale $\alpha = 3.23\thinspace\mathrm{m}$ and shape $\beta = 1.75$ has
>
> $$\Gamma(1 + 1/1.75) = \Gamma(1.5714) \approx 0.8906$$
>
> $$E[H_s] = 3.23 \times 0.8906 \approx 2.88\thinspace\mathrm{m}$$
>
> $$\sigma_{H_s} \approx 1.70\thinspace\mathrm{m}, \qquad \delta_{H_s} \approx 0.59$$
>
> The shape $1.75$ is below $2$, so this $H_s$ model is slightly more right-skewed than a Rayleigh distribution. A wind-speed shape near $2.2$, as in the joint model $\alpha_u = 2.209$, $\beta_u = 9.409$, sits between the Rayleigh and the symmetric cases.


---
## Weibull distribution (3 parameter)

The three-parameter Weibull distribution adds a location, or threshold, $\varepsilon$. The variable is Weibull above that threshold and has probability zero below it. The extra parameter lets the lower end of an $H_s$ or wind-speed sample move away from zero, which is useful when a two-parameter fit is pulled out of shape by the smallest observations.

For $x \ge \varepsilon$,

$$
F_X(x) = 1 - \exp\left\lbrace-\left(\frac{x-\varepsilon}{\lambda}\right)^k\right\rbrace
$$

$$
f_X(x) = \frac{k}{\lambda}\left(\frac{x-\varepsilon}{\lambda}\right)^{k-1}
\exp\left\lbrace-\left(\frac{x-\varepsilon}{\lambda}\right)^k\right\rbrace
$$

$k > 0$ is the shape, $\lambda > 0$ is the scale, and $\varepsilon$ is the location. The support is $[\varepsilon, \infty)$. Setting $\varepsilon = 0$ returns the two-parameter Weibull distribution. Setting $k = 1$ returns a shifted exponential distribution with mean $\varepsilon + \lambda$.

The same shape interpretation as in the two-parameter model applies to $k$. The quantile is the two-parameter quantile, shifted by $\varepsilon$:

$$
x_p = \varepsilon + \lambda\left[-\ln(1-p)\right]^{1/k}
$$

> [!NOTE]
> **Properties**
>
> $X - \varepsilon$ is a two-parameter Weibull variable with the same $k$ and $\lambda$. The raw moments about the threshold are therefore
>
> $$E[(X-\varepsilon)^n] = \lambda^n \thinspace\Gamma\negthinspace\left(1 + \frac{n}{k}\right)$$
>
> A shift does not change central moments, so the variance, skewness and kurtosis are exactly the two-parameter expressions:
>
> $$E[X] = \varepsilon + \lambda\thinspace\Gamma\negthinspace\left(1 + \frac{1}{k}\right)$$
>
> $$\mathop{\mathrm{Var}}\nolimits[X] = \lambda^2\left[\Gamma\negthinspace\left(1+\frac{2}{k}\right) - \Gamma\negthinspace\left(1+\frac{1}{k}\right)^2\right]$$
>
> and $\gamma_1(k)$, $\gamma_2(k)$ are the formulas in the two-parameter section.
>
> Method of moments now has three equations and uses the third moment.
> 1. Match the sample skewness to $\gamma_1(k)$ and solve for the shape. Skewness does not depend on $\lambda$ or $\varepsilon$.
> 2. Match the sample variance to $\mathop{\mathrm{Var}}\nolimits[X]$ and solve for the scale $\lambda$.
> 3. Match the sample mean and solve for the location,
>
> $$\varepsilon = E[X] - \lambda\thinspace\Gamma\negthinspace\left(1+\frac{1}{k}\right)$$

> [!IMPORTANT]
> **Important**
>
> The fitted location has to lie at or below every observation used in the fit. An observation smaller than $\varepsilon$ has probability zero under the fitted model, so that fit has to be rejected or the location has to be constrained to the smallest observation.
>
> For $H_s$ and wind speed the solved $\varepsilon$ is sometimes negative. The formula still defines a valid distribution on $[\varepsilon, \infty)$. Before the model is used for a physical variable, compute $F_X(0)$. A negligible probability below zero means the negative part of the support does not affect design values. The upper quantiles, which control the extreme $H_s$, are sensitive to $k$ and $\lambda$ and move when $\varepsilon$ is freed. Comparing the two-parameter and three-parameter quantiles at the same return period is the check asked for when both models are fitted to the same $H_s$ sample.

In the notation of many offshore references the same function is written

$$
F_X(x) = 1 - \exp\left\lbrace-\left(\frac{x-\varepsilon}{\alpha}\right)^{\beta}\right\rbrace, \qquad x \ge \varepsilon
$$

with scale $\alpha = \lambda$ and shape $\beta = k$. That is the form referred to as the three-parameter Weibull model in the assignments.


---
## Generalized extreme value distribution

[Generalized extreme value distribution - Wikipedia](https://en.wikipedia.org/wiki/Generalized_extreme_value_distribution)

The generalized extreme value distribution, written GEV, is the distribution of the maximum of a large sample from a single parent distribution. It collects three classical extreme-value types into one function through a shape parameter $\xi$.

- $\xi = 0$ is the Gumbel distribution of the previous section. The upper tail is light and the support is the whole real line.
- $\xi > 0$ is the Fréchet type. The support is bounded on the left and the upper tail is heavy. Moments of high order cease to exist once $\xi$ is large.
- $\xi < 0$ is the extreme-value Weibull, also called the Type III extreme value distribution. The support is bounded on the right: there is a finite upper endpoint. This function is a model for maxima. The two-parameter and three-parameter Weibull distributions above are a different family, used for $H_s$ and wind speed on a half-line $[\varepsilon, \infty)$.

With location $\mu$, scale $\beta > 0$ and shape $\xi$, the cumulative distribution function is

$$
F_X(x) =
\begin{cases}
\exp\left\lbrace-\left[1 + \xi\dfrac{x-\mu}{\beta}\right]^{-1/\xi}\right\rbrace, & \xi \ne 0 \\
[10pt]
\exp\left\lbrace-\exp\left\lbrace-\dfrac{x-\mu}{\beta}\right\rbrace\right\rbrace, & \xi = 0
\end{cases}
$$

The expression under the power is positive:

$$
1 + \xi\frac{x-\mu}{\beta} > 0
$$

Hence the support is

$$
\begin{aligned}
\xi > 0: \quad & x > \mu - \beta/\xi \\
\xi < 0: \quad & x < \mu - \beta/\xi \\
\xi = 0: \quad & -\infty < x < \infty
\end{aligned}
$$

The scale $\beta$ plays the same role as the Gumbel scale. It is written $\sigma$ in many references. It is a parameter of the distribution, and it equals the standard deviation only for one particular value of $\xi$.

The quantile at non-exceedance probability $p \in (0,1)$ is

$$
x_p =
\begin{cases}
\mu + \dfrac{\beta}{\xi}\left[(-\ln p)^{-\xi} - 1\right], & \xi \ne 0 \\
[8pt]
\mu - \beta\ln(-\ln p), & \xi = 0
\end{cases}
$$

As $\xi \to 0$, the power form converges to the Gumbel form. A $T$-year return level from an annual-maximum fit is $x_p$ at $p = 1 - 1/T$.

> [!NOTE]
> **Properties**
>
> Write $g_k = \Gamma(1 - k\xi)$. The mean exists for $\xi < 1$, the variance for $\xi < 1/2$, the skewness for $\xi < 1/3$ and the kurtosis for $\xi < 1/4$. For $\xi \ne 0$,
>
> $$E[X] = \mu + \beta\thinspace\frac{g_1 - 1}{\xi}$$
>
> $$\mathop{\mathrm{Var}}\nolimits[X] = \beta^2\thinspace\frac{g_2 - g_1^2}{\xi^2}$$
>
> $$
> \gamma_1 = \mathop{\mathrm{sgn}}\nolimits(\xi)\thinspace
> \frac{g_3 - 3g_1 g_2 + 2g_1^3}{\left(g_2 - g_1^2\right)^{3/2}}
> $$
>
> $$
> \gamma_2 =
> \frac{g_4 - 4g_1 g_3 + 6g_1^2 g_2 - 3g_1^4}{\left(g_2 - g_1^2\right)^{2}}
> $$
>
> $\mathop{\mathrm{sgn}}\nolimits(\xi)$ is $+1$ when $\xi > 0$ and $-1$ when $\xi < 0$. The $\xi \to 0$ limits are the Gumbel moments
>
> $$
> E[X] \to \mu + \gamma_E\beta, \qquad
> \mathop{\mathrm{Var}}\nolimits[X] \to \frac{\pi^2}{6}\beta^2, \qquad
> \gamma_1 \to 1.13955, \qquad
> \gamma_2 \to 5.4
> $$
>
> A positive $\xi$ increases the right-tail weight, the skewness and the kurtosis. Past $\xi = 1/4$ the kurtosis is infinite, past $\xi = 1/3$ the skewness is infinite, past $\xi = 1/2$ the variance is infinite, and past $\xi = 1$ the mean is infinite. A negative $\xi$ pulls the upper endpoint $\mu - \beta/\xi$ toward the body of the data. Sufficiently negative $\xi$ produces a negative skewness, because the upper tail has been cut off.

The shape $\xi$ is the parameter that decides whether a Gumbel model is enough. Estimating $\xi$ from a short series of annual maxima is uncertain, because the shape is determined by a few of the largest observations. For that reason a Gumbel model ($\xi$ fixed at $0$) is often retained unless the data give a clear reason to free $\xi$.


---
## Generalized lambda distribution

[Generalized lambda distribution - Wikipedia](https://en.wikipedia.org/wiki/Generalized_lambda_distribution)

The generalized lambda distribution, written GLD, is a four-parameter empirical model. It is defined through its quantile function, and the density is recovered by differentiating that function. With four parameters it can represent symmetric and skewed shapes, light and heavy tails, and supports that are bounded on one side, bounded on both sides, or unbounded. It is the model to consider when a named distribution in the sections above is too rigid for the measured skewness and kurtosis.

The parameterization below is the FKML form (Freimer, Kollia, Mudholkar and Lin, 1988). For $u \in (0,1)$,

$$
Q(u) = \lambda_1 + \frac{1}{\lambda_2}
\left[
\frac{u^{\lambda_3} - 1}{\lambda_3} -
\frac{(1-u)^{\lambda_4} - 1}{\lambda_4}
\right]
$$

$\lambda_1$ is a location parameter and $\lambda_2 > 0$ is a scale parameter. $\lambda_3$ and $\lambda_4$ are shape parameters. They are associated with the two tails separately. When a shape parameter is zero, the corresponding fraction is replaced by its limit:

$$
\lim_{\lambda \to 0}\frac{u^{\lambda} - 1}{\lambda} = \ln u
$$

A random draw is immediate once the parameters are known, which is why the GLD fits the Monte Carlo workflow of the course. Draw $U \sim \mathrm{Uniform}(0,1)$ and set $X = Q(U)$.

The cumulative distribution function is the inverse of $Q$. It is computed numerically. The density at $x = Q(u)$ follows by differentiating the quantile function,

$$
f_X\big(Q(u)\big) = \frac{\lambda_2}{u^{\lambda_3 - 1} + (1-u)^{\lambda_4 - 1}}
$$

because

$$
Q'(u) = \frac{1}{\lambda_2}\left[u^{\lambda_3 - 1} + (1-u)^{\lambda_4 - 1}\right]
$$

and $f_X(x) = 1/Q'(u)$ at $u = F_X(x)$.

The signs of the shape parameters set the support.

| $\lambda_3$ | $\lambda_4$ | Support |
| --- | --- | --- |
| $> 0$ | $> 0$ | both endpoints finite |
| $\le 0$ | $> 0$ | unbounded below, finite upper endpoint |
| $> 0$ | $\le 0$ | finite lower endpoint, unbounded above |
| $\le 0$ | $\le 0$ | unbounded on both sides |

$\lambda_3$ governs the left tail and $\lambda_4$ governs the right tail. A more negative shape parameter produces a heavier tail on that side. Unequal shape parameters produce skewness.

Two classical distributions are exact members.

- $\lambda_3 = \lambda_4 = 1$ gives a uniform distribution on $[\lambda_1 - 1/\lambda_2,\hspace{0.28em} \lambda_1 + 1/\lambda_2]$.
- $\lambda_3 = \lambda_4 = 0$ gives a logistic distribution with mean $\lambda_1$ and variance $\pi^2/(3\lambda_2^2)$. Its skewness is $0$ and its kurtosis is $4.2$.

A symmetric GLD with $\lambda_3 = \lambda_4 \approx 0.1349$ is very close to a normal distribution. Other choices of $(\lambda_3, \lambda_4)$ approximate exponential, lognormal, Weibull and Gumbel shapes closely enough for fitting, which is the practical use of the family.

> [!NOTE]
> **Properties**
>
> The moment of order $r$ is finite when $\lambda_3 > -1/r$ and $\lambda_4 > -1/r$. In particular the mean requires both shape parameters to exceed $-1$, the variance requires them to exceed $-1/2$, the skewness requires them to exceed $-1/3$, and the kurtosis requires them to exceed $-1/4$. A tail can be heavy enough that the variance is finite and the kurtosis is infinite. Four-moment fitting is then unavailable, and that itself is information about the tail.
>
> For $\lambda_3 > -1$, $\lambda_4 > -1$ and both shapes nonzero,
>
> $$E[X] = \lambda_1 + \frac{1}{\lambda_2}\left(\frac{1}{\lambda_4 + 1} - \frac{1}{\lambda_3 + 1}\right)$$
>
> For $\lambda_3 > -1/2$, $\lambda_4 > -1/2$ and both shapes nonzero, write
>
> $$\alpha_1 = \frac{1}{\lambda_4+1} - \frac{1}{\lambda_3+1}$$
>
> and write $B(a,b) = \Gamma(a)\Gamma(b)/\Gamma(a+b)$ for the beta function. Then
>
> $$
> \begin{aligned}
> \mathop{\mathrm{Var}}\nolimits[X] = \frac{1}{\lambda_2^2}\Bigg(&
> \frac{2}{(\lambda_3+1)(2\lambda_3+1)} + \frac{2}{(\lambda_4+1)(2\lambda_4+1)} \\
> &- \frac{2}{\lambda_3\lambda_4}
> \left[B(\lambda_3+1,\lambda_4+1) - \frac{1}{\lambda_3+1} - \frac{1}{\lambda_4+1} + 1\right] - \alpha_1^2
> \Bigg)
> \end{aligned}
> $$
>
> The third and fourth central moments are finite combinations of beta functions of the same kind. They depend on $(\lambda_3, \lambda_4)$ only. Location and scale are then recovered from the mean and the variance, exactly as $\varepsilon$ and $\lambda$ are recovered for the three-parameter Weibull distribution after the shape has been fixed. The explicit third- and fourth-moment formulas are long; in calculation they are evaluated by expanding $E[(Q(U) - E[X])^n]$ with $U$ uniform on $(0,1)$.

> [!IMPORTANT]
> **Important**
>
> The GLD is an empirical model. The parameters $\lambda_3$ and $\lambda_4$ describe the measured shape; they are not derived from an event-counting argument or from a narrow-banded Gaussian sea. A fit is useful when the sample skewness and kurtosis fall outside the curves that Weibull, lognormal or Gumbel can reach, and when the support type (one bounded end, two bounded ends, or neither) is part of what the data require.
>
> Matching the first four moments produces a nonlinear system in $(\lambda_3, \lambda_4)$. Solutions are found numerically. Some moment combinations correspond to more than one parameter pair, and some moment combinations correspond to none, because the region of $(\gamma_1, \gamma_2)$ that the GLD can reach is bounded. A fitted pair has to be checked against the moment-existence limits above and against the intended support.


---
## How the models connect

The families above overlap on purpose. Recognising the overlap keeps the parameterizations in the assignments consistent with each other.

- Exponential, with mean $\lambda$, is Weibull with shape $k = 1$ and scale $\lambda$.
- Rayleigh crest height, with elevation standard deviation $\sigma_Z$, is Weibull with shape $k = 2$ and scale $\lambda = \sigma_Z\sqrt{2}$.
- Two-parameter Weibull is three-parameter Weibull with location $\varepsilon = 0$.
- Gumbel for maxima is GEV with shape $\xi = 0$ and the same location and scale.
- Lognormal is the exponential of a normal variable.
- Uniform and logistic are exact GLD members; normal, exponential, Weibull and Gumbel shapes are GLD approximations.

A compact record of the supports and the first two moments:

| Distribution | Support | Mean | Variance |
| --- | --- | --- | --- |
| Poisson($\lambda$) | $k = 0, 1, 2, \ldots$ | $\lambda$ | $\lambda$ |
| Uniform$(a,b)$ | $[a, b]$ | $(a+b)/2$ | $(b-a)^2/12$ |
| Exponential($\lambda$) | $[0, \infty)$ | $\lambda$ | $\lambda^2$ |
| Normal($\mu, \sigma^2$) | $(-\infty, \infty)$ | $\mu$ | $\sigma^2$ |
| Lognormal($\mu_Z, \sigma_Z$) | $(0, \infty)$ | $\exp(\mu_Z + \sigma_Z^2/2)$ | $(e^{\sigma_Z^2}-1)\exp(2\mu_Z+\sigma_Z^2)$ |
| Rayleigh crest ($\sigma_Z$) | $[0, \infty)$ | $\sigma_Z\sqrt{\pi/2}$ | $\sigma_Z^2(4-\pi)/2$ |
| Gumbel max ($\mu, \beta$) | $(-\infty, \infty)$ | $\mu + 0.57722\thinspace\beta$ | $\pi^2\beta^2/6$ |
| Weibull 2p $(k, \lambda)$ | $[0, \infty)$ | $\lambda\Gamma(1+1/k)$ | $\lambda^2[\Gamma(1+2/k)-\Gamma(1+1/k)^2]$ |
| Weibull 3p $(k, \lambda, \varepsilon)$ | $[\varepsilon, \infty)$ | $\varepsilon + \lambda\Gamma(1+1/k)$ | same as Weibull 2p |
| GEV $(\mu, \beta, \xi)$ | depends on $\xi$ | $\mu + \beta(\Gamma(1-\xi)-1)/\xi$ | $\beta^2[\Gamma(1-2\xi)-\Gamma(1-\xi)^2]/\xi^2$ |
| GLD FKML | depends on $(\lambda_3, \lambda_4)$ | see the GLD section | see the GLD section |

Skewness and kurtosis are constants for the Poisson (given $\lambda$), uniform, exponential, normal, Rayleigh and Gumbel models. They are functions of one shape parameter for the lognormal, Weibull and GEV models. For the GLD they are functions of the two tail parameters $\lambda_3$ and $\lambda_4$. That count of free shape parameters is the practical difference among the models when a sample is fitted by the method of moments.

