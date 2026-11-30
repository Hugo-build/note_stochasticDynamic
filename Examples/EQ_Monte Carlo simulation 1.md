
# **Monte Carlo wind power**


> [!NOTE]
> **Question**
>
> wind speed $U$ is following a 2-parameter Weibull distribution. And 
>the captured wind power can be expressed as $P=\frac{1}{2}\rho_a A \thinspace4a(1-a^2) U^3$. $A$ is the area of the disk, $\rho_a$ is the density of air and $a$ is the axial induction factor for the wind turbine.
>For convenience, we can write $C_p =4a(1-a^2)$ as the power coefficient, and we have:
>
>$$P=\frac{1}{2}\rho_a A C_p \hspace{0.28em}U^3$$
>
>Based on  the fact that the mean wind speed $U$ is following a 2-parameter Weibull distribution, (1) how is the CDF or wind power production $P$ expressed? (2) If we already obtain the parameters, how can we perform the Monte-Carlo simulations to estimate the 90% confidence interval of the fitted probability model of variable $P$?



> [!TIP]
> **Solution**
>
>The mean wind speed $U$ is following a 2-parameter Weibull distribution. We can note:
>
> $$F_U(u) = 1-e^{-(u/\alpha)^\beta}$$
>
> For $P=\frac{1}{2}\rho_a A C_p \hspace{0.28em}U^3 = k U^3$ (we let $k=\frac{1}{2}\rho_a A C_p$, which is a constant for $U$), we have
>
> $$ U = (\frac{P}{k})^{\frac{1}{3}}$$
>
> Since  $U = (\frac{P}{k})^{\frac{1}{3}}$ gives positive relationship between U and P, we can write
>
> $$ F_{P}(p) = P(P\leq p) = P(U \leq (\frac{p}{k})^{\frac{1}{3}} )$$
>
> $$P(U \leq (\frac{p}{k})^{\frac{1}{3}} ) = F_U((\frac{p}{k})^{\frac{1}{3}})$$
>
> Then,
>
> $$ F_{P}(p) = F_U((\frac{p}{k})^{\frac{1}{3}}) = 1-exp(-((\frac{p}{k})^{\frac{1}{3}}/\alpha)^\beta)$$
>
> ---
> With a constructed $F_{P}(p)$, we perform Monte-Carlo simulations to perform uncertainty quantification.
> 1. We replace the $F_{P}(p)$ with $u$, and u is random number in the range (0,1).
> 2. With $N$ random $u$ values, we can find out $N$ corresponding $p$ values.
> 3. The obtained $p$ values can enable a new moment estimation, getting $(\alpha_1, \beta_1)$ as the first group of estimation using Monte-Carlo data.
> 4. We perform the Monte-Carlo simulations for $M$ rounds, and we can perform moment estimation for $M$ rounds, obtaining $\lbrace(\alpha_1, \beta_1), (\alpha_1, \beta_1),\cdots, (\alpha_M, \beta_M)\rbrace$.
> 5. Using the samples of $\alpha$, and samples of $\beta$, we can either use moment estimation to estimate $f_{\alpha}(\alpha), f_{\beta}(\beta)$ as normal distributions, or we use bootstrap method to find out the 90\% confidence interval.



