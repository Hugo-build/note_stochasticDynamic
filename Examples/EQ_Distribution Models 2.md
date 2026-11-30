
---
# **Lognormal Distribution**

The PDF for lognormal distribution takes the $Z = \ln Y$ following a normal distribution.

$$f_Z(z) = \frac{1}{\sigma_z\sqrt{2 \pi}} exp\lbrace-\frac{1}{2}(\frac{z-\mu_z}{\sigma_z})^2\rbrace$$

Then, the PDF for variable $Y=e^Z$ can be found as

$$f_Y(y) = \frac{1}{y\sigma_y\sqrt{2 \pi}} exp\lbrace-\frac{1}{2}(\frac{\ln y-\mu_z}{\sigma_z})^2\rbrace,\hspace{0.28em} y\geq0$$

This is the PDF of a lognormal distribution.
For the lognormal distribution, we have the properties as
> [!NOTE]
> **Properties**
>
>$$\mu_Z = \ln \left[ \frac{\mu_Y^2}{\sqrt{\sigma_Y^2 + \mu_Y^2}} \right]$$
>
>$$\sigma_Z^2 = \ln \left[ \frac{\sigma_Y^2 + \mu_Y^2}{\mu_Y^2} \right]$$


> [!NOTE]
> **Question**
>
>Lognormal distribution is one common statistical model for extreme events or large values. For example, we can model the significant wave height $H_s$ as a lognormal distribution. If we have a lognormal distribution, where $\mu=1.8$ and $\sigma=1$, what is the probability that the  $H_s$ exceeds 8[m]?
>
>$$f_{Hs}(h) = \frac{1}{h\sigma\sqrt{2 \pi}} exp\lbrace-\frac{1}{2}(\frac{\ln h-\mu}{\sigma})^2\rbrace,\hspace{0.28em} h\geq0$$

![](../03_Random%20variables%20and%20probability/Figs/StandardGuassianTable.png)


> [!TIP]
> **Solution**
>
>Since $H_s$ follows a lognormal distribution, the term $Z=\ln{H_s}$ follows a normal distribution. If we are going to find out $P(H_s > 8)$, it is equivalent to
>find out $P(Z > ln(8))$.
>
>$$P(Z > ln(8)) = 1-(Z \leq ln(8)) = 1 - F_Z(z)$$
>
>The $F_Z(z)$ is a normal/Gaussian distribution with $\mu=3.2$ and $\sigma=1$, we can use the lookup table of standard Gaussian distribution to find out:
>
>$$1 - F_Z(z) = 1-\Phi(\frac{ln(8)-1.8}{1}) = 1-\Phi(0.28) = 1-(1-\Phi(-0.28)) = 0.3897$$
>


> [!NOTE]
> **Question (use the same parameters as above)**
>
>What is the probability that the  $H_s$ exceeding 16[m]?

> [!TIP]
> **Solution**
>
>Since $H_s$ follows a lognormal distribution, the term $Z=\ln{H_s}$ follows a normal distribution. If we are going to find out $P(H_s > 16)$, it is equivalent to
>find out $P(Z > ln(16))$.
>
>$$P(Z > ln(16)) = 1-(Z \leq ln(16)) = 1 - F_Z(z)$$
>
>The $F_Z(z)$ is a normal/Gaussian distribution with $\mu=1.8$ and $\sigma=1$, we can use the standard Gaussian distribution's lookup table to find out:
>
>$$1 - F_Z(z) = 1-\Phi(\frac{ln(16)-1.8}{1}) = 1-\Phi(0.97) = 1-(1-\Phi(-0.97)) = 0.16$$




---
# **Gumbel Distribution**

The Gumbel distribution is commonly applied in modeling the distribution of  maximum values. The CDF of a Gumbel distribution is as follows

$$F_X(x) = \exp\lbrace -\exp\lbrace-\frac{x-\alpha}{\beta} \rbrace\rbrace$$

> [!NOTE]
> **Properties**
>
>Expected value: 
>
>$$E[X] = \alpha + 0.57722\beta$$
>
>Standard deviation: 
>
>$$STD[X] = 1.28255\beta$$


> [!NOTE]
> **Question**
>
>For the calculating maximum normal stress at the cross-section of a tower base of a turbine, many-rounds of simulation tests are conducted, under a given load case. For each round of simulation-based test, there exits a maximum value. And if we record the maximum values for every round of test, we can use a Gumbel distribution to describe the statistics. We already estimate that  $E[X_{max}] = 12 [MPa]$ and the standard deviation $STD[X_{max}] = 4 [MPa]$. 
>
>What is the probability of having the stress exceeding 20 $[MPa]$?


> [!TIP]
> **Solution**
>
>We are going to find out:
>
>$$P[X_{max}>20] = 1- P[X_{max}\leq20] = 1-F_{X_{max}}(x)$$
>
>$F_{X_{max}}(x)$ is known to follow a Gumbel distribution form, and $E[X_{max}] = 12 [MPa]$, the standard deviation $STD[X_{max}] = 4 [MPa]$. We can estimate the parameters of the Gumbel distribution with:
>
>Expected value: 
>
>$$E[X] = \alpha + 0.57722\beta$$
>
>Standard deviation: 
>
>$$STD[X] = 1.28255\beta$$
>
> We input the values on the left hand:
>
>$$12 = \alpha + 0.57722\beta$$
>
>$$4 = 1.28255\beta$$
>
>And we get:
>
>$$\alpha = 10.21$$
>
>$$\beta = 3.12$$
>
>Then, the CDF for Gumbel distribution can be developed as
>
>$$F_{X_{max}}(x) = \exp\lbrace -\exp\lbrace-\frac{x-\alpha}{\beta} \rbrace\rbrace = \exp\lbrace -\exp\lbrace-\frac{x-10.21}{3.12} \rbrace\rbrace$$
>
>And we have:
>
>$$ 1-F_{X_{max}}(x) = 1-\exp\lbrace -\exp\lbrace-\frac{20-10.21}{3.12} \rbrace\rbrace = 0.042$$
>
>Therefore, the probability of exceeding 20[MPa] is 0.042.
>


> [!NOTE]
> **Question (use the same parameters as above)**
>
>If each $X_{max}$ is the max of each 3-hour measurement, how can we find the 100-year returned value of $X_{max}$? (The 100-year returned period corresponds to the ULS design check)

> [!TIP]
> **Solution**
>
>The 100-year returned $X_{max}$ corresponds to the probability:
>
> $$P(X_{max} > x_{100y}) = 1-F_{X_{max}}(x_{100y}) = \frac{1}{100\ast2920}$$
>
> $\frac{1}{100\ast2920}$ denotes the probability of an 100-year event happens in a 3-hour duration.
> And we solve:
>
> $$1-\exp\lbrace -\exp\lbrace-\frac{x_{100y}-10.21}{3.12} \rbrace\rbrace = \frac{1}{100\ast2920}$$
>
> And we find:
>
> $$x_{100y} = 49.47 [MPa]$$
>
> The 100-year returned 3-hour maximum stress is found to be 49.47 [MPa].
> 




---
# **Weibull distribution**


The PDF for Weibull distribution is given by

$$f_X(x; \alpha,\beta) = \frac{\alpha}{\alpha}(\frac{x}{\alpha})^{\alpha-1} e^{-(x/\alpha)^\beta}$$

The CDF is found as 

$$F_X(x) = 1-e^{-(x/\alpha)^\beta}$$

> [!NOTE]
> **Question**
>
>The length of life $X$, in years, of a brace component of a pontoon follows a Weibull distribution, with $\alpha = 0.01$, $\beta = 2$. What is the probability that it does not fail for 8 years of functioning?


> [!TIP]
> **Solution**
>
> The probability that it does not fail before 8 years of functioning  can be represented by
>
> $$P(X> 8) = 1- P(X\leq 8)$$
>
> And we correlates the cumulative distribution function of Weibull form
>
>  $$P(X\leq 8) = F_X(x=8) = 1-e^{-0.01\ast8^2} = 0.473$$
>
>  $$P(X> 8) = 1- P(X\leq 8) = 1-0.473 = 0.527$$
>
>  Therefore, the probability for it survives beyond 8 years is only 52.7%.



