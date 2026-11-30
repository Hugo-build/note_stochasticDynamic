


# **Wind power distribution (simple case study)**


The PDF for Weibull distribution is given by

$$f_X(x; \alpha,\beta) = \frac{\alpha}{\alpha}(\frac{x}{\alpha})^{\alpha-1} e^{-(x/\alpha)^\beta}$$

The CDF is found as 

$$F_X(x) = 1-e^{-(x/\alpha)^\beta}$$

> [!NOTE]
> **Question**
>
>The mean wind speed $U$ is following a 2-parameter Weibull distribution. And 
>the captured wind power can be expressed as $P=\frac{1}{2}\rho_a A \thinspace4a(1-a^2) U^3$. $A$ is the area of the disk, $\rho_a$ is the density of air and $a$ is the axial induction factor for the wind turbine.
>For convenience, we can write $C_p =4a(1-a^2)$ as the power coefficient, and we have:
>
>$$P=\frac{1}{2}\rho_a A C_p \hspace{0.28em}U^3$$
>
>Based on  the fact that the mean wind speed $U$ is following a 2-parameter Weibull distribution, how is the CDF or wind power production $P$ expressed?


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
> $$F_{P}(p) = 1-exp(-((\frac{p}{\frac{1}{2}\rho_a A C_p})^{\frac{1}{3}}/\alpha)^\beta)$$



> [!NOTE]
> **Question**
>
>The mean wind speed $U$ is following a 2-parameter Weibull distribution. 
>
>$$F_U(u) = 1-e^{-(u/\alpha)^\beta}$$
>
>We have $\alpha=9.049$ and $\beta=2.029$ for a given site in Li et al. (2013). 
>And we consider a case:
>
>| Parameters                        | Values |
| --------------------------------- | ------ |
| diameter of wind turbine disk [m] | 150    |
| density of air [$kg/m^3$]         | 1.2    |
| Power coefficient (assumed to be constant)     | 0.25   |
What is the production power with $P(P\leq p) = 0.95$?

> [!TIP]
> **Solution**
>
>The area of the disk can be found as
>
>$$A = \frac{\pi}{4} D^2 = 17671.46 [m^2]$$
>
>And we have
>
>$$P(P\leq p) = F_P(p) = 1-exp(-((\frac{p}{\frac{1}{2}\times 1.2\times 17671.46 \times 0.25})^{\frac{1}{3}}/9.049)^{2.029})$$
>
>We solve:
>
>$$1-exp(-((\frac{p}{\frac{1}{2}\times 1.2\times 17671.46 \times 0.25})^{\frac{1}{3}}/9.049)^{2.029}) = 0.95$$
>
>We obtain:
>
>$$p=9.8 [MW]$$


> [!NOTE]
> **Question**
>
>The 95% probability yields wind speed about 18 [m/s], which is at rated wind speed range. Indeed, for the rated wind speeds, the power for this turbine is approximately 5.6 [MW]. What is the reason that we get a larger estimation here? How to improve the estimation?


> [!TIP]
> **Solution**
>
>The $C_p$ coefficient is not estimated well. Since the controller will manipulate the induction factor as wind speed changes. The exact $C_p$ is lower than the value we assumed. The reduction of induction factor is implemented either by change the pitch angle of the blades or change the tip-speed ratio.
>
>To improve the estimation, there should be a lookup table to map between the wind speeds with the corresponding induction factors. 


> [!NOTE]
> **Cite**
>
>Li, L, Gao, Z, & Moan, T. "Joint Environmental Data at Five European Offshore Sites for Design of Combined Wind and Wave Energy Devices." _Proceedings of the ASME 2013 32nd International Conference on Ocean, Offshore and Arctic Engineering_. _Volume 8: Ocean Renewable Energy_. Nantes, France. June 9–14, 2013. V008T09A006. ASME. [https://doi.org/10.1115/OMAE2013-10156](https://doi.org/10.1115/OMAE2013-10156)













