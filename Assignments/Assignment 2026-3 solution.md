
> [!CAUTION]
> **Caution**
>
>The solution provided in this document is just an example solution. You are encouraged to extend based on the example solutions.




---
# **Problem 1: Random variables & probabilistic models**

### A)
We recorded a wave time series at the north sea, with the significant wave height of $4[m]$,  and we assume it is a Gaussian process of zero mean.

![|500](../03_Random%20variables%20and%20probability/Figs/Example_waveTimeSeries.png)
Please calculate the probability that the wave elevation exceeds $3[m]$. You can use the standard Gaussian table:

![](../03_Random%20variables%20and%20probability/Figs/StandardGuassianTable.png)

> [!TIP]
> **Hint**
>
>Standard deviation of wave elevation can be found as
>
>$$\sigma = \frac{1}{4}H_s$$

> [!TIP]
> **Solution**
>
>We have:
>Standard deviation of wave elevation found as
>
>$$\sigma = \frac{1}{4}H_s = \frac{1}{4} = 1 [m]$$
>
>And the mean elevation is 
>
>$$\mu = 0$$
>
>The standard Gaussian distribution is
>
>$$f_X(x) = \frac{1}{\sqrt{2 \pi}} exp\lbrace-\frac{x^2}{2}\rbrace$$
>
>For a standard Gaussian distribution,
>
>$$P[X>3] = P[X<=-3]$$
>
>This is due to the symmetry of the standard Gaussian distirbution.
>Then,
>
>$$P[X>3] = P[X<=-3] = 0.0013$$



### B)
With a distribution of annual largest individual wave height $H_{1yr}$, is given  by:

$$F_{H_{1yr}}(h) = exp\lbrace-exp\lbrace-(\frac{h-\alpha}{\beta})\rbrace\rbrace$$

When we have this distribution fitted for the estimated extreme wave heights, both inherent uncertainties and epistemic uncertainties are included. 

*B1)* This distribution is a Gumbel distribution, which is widely used for describing the distribution of maximums. Could you explain about how can we find the parameters based on a very sufficient batch or data.

> [!TIP]
> **Hint**
>
> Refer to the properties of the distribution


> [!TIP]
> **Solution**
>
>The CDF of a Gumbel distribution is as follows

$$F_X(x) = \exp\lbrace -\exp\lbrace-\frac{x-\mu}{\beta} \rbrace\rbrace$$

And it has properties as follows:
>Expected value: 
>
>$$E[X] = \mu + 0.57722\beta$$
>
>Standard deviation: 
>
>$$STD[X] = 1.28255\beta$$
>
>where $\beta>0$ is the scale parameter and $\mu$ is the location parameter of the distribution.  The skewness is 1.14, and check: [The Extreme Value Distribution (randomservices.org)](https://www.randomservices.org/random/special/ExtremeValue.html) and [Gumbel distribution - Wikipedia](https://en.wikipedia.org/wiki/Gumbel_distribution)
>
>For fitting such a distribution, We can use the sample data's standard deviation to find the $\beta$, and we can further use the sample data's mean value to find the value $\mu$.
>




*B2)* Could you tell what is the difference between aleatory uncertainty and epistemic uncertainty? 

> [!TIP]
> **Solution**
>
>Inherent randomness (aleatory uncertainty):
>Includes all uncertainties that are of an inherent random nature.
>Example: Annual maximum wave height at a given sea location.
>
>---
>Epistemic uncertainties:
>This class includes uncertainties due to our lack of knowledge.
>This type of uncertainty can be eliminated or reduced by collecting more data or learning.
>
>Examples: Parameters in the distribution of annual maximum wave height at a given sea location. The height of an adult.

*B3)* Could you specify which terms in this equation are carrying inherent uncertainty and which are associated with epistemic uncertainty?

> [!TIP]
> **Solution**
>
>'h' represents inherent uncertainty due to the natural variability in the observed data (aleatory uncertainty).
>
>'a' and 'b' represent epistemic uncertainty due to our lack of precise knowledge about the true values of the distribution parameters (model uncertainty).


### C) 
The figure below shows a road intersection. Cars driving to the north can only turn left when the light is green. The expected number of cars turning left is 2 per minute. The duration of red light for left turn is 60s. The waiting lane has a capacity of three cars. The fourth car will block the main north-going lane.

![](../03_Random%20variables%20and%20probability/Figs/Example_road.png)
*C1)* Select a probabilistic model for the number of cars in the waiting lane. Specify the assumptions you make in this connection.

*C2)* What is the probability for blocking the main lane?


> [!TIP]
> **Hint**
>
>Think about this problem as a "number of time interval" problem.


> [!TIP]
> **Solution**
>
>*C1)*
>We can assume with a reasonable accuracy:
>1) Cars can arrive randomly in time. (we ignore the fact -> other traffic light regulating intersections close to this one.)
>2) Cars will arrive at a time. (With a single main lane, this assumption works fine)
>3) The arrival rate is independent of time.  (The rate will vary over the day. Our analysis is therefore restricted to a shorter priod where we can assume constant rate. Since we are to investigate waiting lane capacity, we should consider the rush hours.)
>
>With these assumptions fulfilled, a Poisson distribution can reasonably describe this physical problem. The expected rate of cars turning left per interval (60s):
>
>$$\lambda = 2$$
>
>---
>*C2)*
>Since the red traffic light lasts for 60s, we select 60s as the period to be considered. Denoting the number of cars arriving in 60s for $X$. The probability of blocking the main lane is:
>
>$$
>\begin{aligned}
>p[X>3] &= 1-p[X\leq 3]
>\\
>& = 1- (p[X=0]+p[X=1]+p[X=2]+p[X=3])
>\end{aligned}
>$$
>
>For a Poisson distribution, the probability mass function of $X$ is noted as:

$$P(X=k) = \frac{\lambda^k e^{-\lambda}}{k!}$$

In our problem, 

$$P(X=x) = \frac{2^x e^{-2}}{x!}$$

By introducing $x = 0, 1, 2, 3$, one finds:

$$
\begin{aligned}
p[X>3] &= 1-p[X\leq 3]
\\
& = 1- 0.8571 = 0.1429
\end{aligned}
$$



---
# **Problem 2 - Joint distribution**

When we are having the design check to an offshore fish cage.
![|500](figs/example_cageInWater.png)
We set $\lbrace H_s, T_p, U_c, \Theta_{wc}\rbrace$, as the important design parameters.
- $H_s$ is the significant wave height.
- $T_p$ is the peak period of wave.
- $U_c$ is the speed of ocean current.
- $\Theta_{wc}$ is the relative direction between the propagation between wave and current .

Now, we need to develop the joint distribution of the sea state. 
*1)* Can you derive the equations for this question? Which part would you guess can be simplified? ( can freely express your idea)

> [!TIP]
> **Solution**
>
>The joint distribution of these four variables can be expanded using the Bayes' rule.
>
>$$f_{H_s,T_p,U_c,\Theta_{wc}} = f_{H_s}(h)(t|h)\hspace{0.28em}f_{T_p|H_s}(t|h)\hspace{0.28em}f_{\Theta|H_s,T_p}(\theta|h,t)\hspace{0.28em}f_{U_c|H_s,T_p,\Theta}(u|h,t,\theta)$$
>
>For simplicity,
>$f_{U_c|H_s,T_p,\Theta}(u|h,t,\theta)$ can be reduced to $f_{U_c|\Theta}(u|\theta)$, since current speed is more related to the current direction, less related to wave properties. 





---
# **Problem 3 - Transformation of variables**

### A)
The exponential distribution of X is given below

$$F_X(x) = 1-exp\lbrace-\frac{x}{\lambda}\rbrace; \hspace{0.28em} x\geq0$$

Before you know the value of an observation, i.e. the observation is a random variable, the cumulative probability of this future observation is also a random variable. Denoting a priori value of $F_X(x)$ by $U$, we have:

$$U = 1-exp\lbrace-\frac{X}{\lambda}\rbrace; \hspace{0.28em} X\geq 0$$

Determine the distribution function of U.
> [!TIP]
> **Hint**
>
>Hint: use transformation of variables, $U=g(X)$ as shown in the equation above. the distribution of X is known as exponential distribution.

> [!TIP]
> **Solution**
>
>$U=g(X)$ can be found as an increasing function, or we note:
>
>$$\frac{dU}{dX} = \frac{1}{\lambda}exp\lbrace-\frac{X}{\lambda}\rbrace > 0$$
>
>We use the rule with CDF transformations, 
>
>$$
>\begin{aligned}
>F_U(u) &= F_X(g^{-1}(u))
>\\
>&\text{we can get } g^{-1}(u) = -\lambda \ln(1-u)
>\\
>& = 1- exp\lbrace- \frac{\lambda \ln(1-u)}{\lambda}\rbrace
>\\
>& = u
>\end{aligned}
>$$
>
>We differentiate the CDF function, obtaining the PDF
>
>$$f_U(u) = \frac{dF_U(u)}{du} = 1$$
>



### B)
The over-turning moment $M$ on a jacket platform can be approximated as:

$$M = \alpha H^{\beta}$$

$H$ is the wave height, $\alpha$ and $\beta$ are known constraints.

![](../03_Random%20variables%20and%20probability/Figs/Example_jacket_fortransform.png)

It is also known that the wave height H follows the Rayleigh distribution as below:

$$F_H(h) = 1-exp\lbrace-(\frac{h}{s})^2\rbrace; \hspace{0.28em} h\geq0$$

$s$ is a known constant. Find the cumulative density function (CDF) and probability density function (PDF) of $M$, $F_M(m)$ and $f_M(m)$. 

> [!TIP]
> **Solution**
>
> The overturning moment is given by:
>
> $$M = \alpha H^{\beta}$$
>
> and the cumulative distribution of $M$ is given by
>
> $$
> \begin{aligned}
> F_M(x) &= P[M\leq m] = P[\alpha H^{\beta} \leq m]
> \\
> & =P[H \leq (\frac{m}{\alpha})^{\frac{1}{\beta}}]
> \\
> & =F_H((\frac{m}{\alpha})^{\frac{1}{\beta}})
> \\
> & = 1-exp\lbrace-(\frac{(m/\alpha)^{\frac{1}{\beta}}}{s})^2\rbrace
> \end{aligned}
> $$
>
> The probability density function of $M$ can be found as
>
> $$
> \begin{aligned}f_M(m) &= \frac{dF_M(m)}{dm}
> \\
> & = \frac{2}{\alpha \beta s^2}(\frac{m}{\alpha})^{\frac{2}{\beta}-1} exp\lbrace-(\frac{(m/\alpha)^{\frac{1}{\beta}}}{s})^2\rbrace
> \end{aligned}
> $$



### C)
In probability theory and statistics, the the Gumbel distribution can be used to model the distribution of the maximum or the minimum of a number of samples of various distributions. The formulations of the Gumbel distribution to model the maximum and the minimum are different.

$X$ is the minimum of a sample, and $X$ follows Gumbel distribution for minimum.
The CDF function of X is given as below:

$$F_X(x) = 1-\exp\lbrace -\exp\lbrace\frac{x+\mu}{\beta} \rbrace\rbrace$$

Now denote, $Y$ is the maximum of the sample and it follows Gumbel distribution for the maximum. Use transformation of variables, derive the CDF function of $Y$.

> [!TIP]
> **Hint**
>
> (hint: to model the maximum value, use the negative of the original values, i.e., $Y=-X$)

> [!TIP]
> **Solution**
>
>$$
>\begin{aligned}P[Y\leq y] &= P[-X\leq y] = P[X\geq -y]
>\\
>&= 1-P[X<-y]
>\\
>&\text{since the probability function is continous}
>\\
>&= 1- P[X\leq-y]
>\\
>&= 1- F_X(-y)
>\\
>&= 1-(1-\exp\lbrace -\exp\lbrace\frac{-y+\mu}{\beta} \rbrace\rbrace)
>\\
>&= \exp\lbrace -\exp\lbrace-\frac{y-\mu}{\beta} \rbrace\rbrace\end{aligned}
>$$

