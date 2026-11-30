
> [!IMPORTANT]
> **Important**
>
>- Submission date: 12th September.
>- Submit on canvas.
>- It is encouraged to consult our LLM-based TA: 🤖  [OFF585 TA](https://poe.com/OFF585_trial_TA), or any other AI tools.

---
# **Problem 1: Random variables & probabilistic models**

### A)
We recorded a wave time series at the north sea, as shown in the following figure, with the significant wave height of $4[m]$, and we assume it is a Gaussian process of zero mean.

![|500](../../03_Random%20variables%20and%20probability/Figs/Example_waveTimeSeries.png)

Please calculate the probability that the wave elevation exceeds $3[m]. You can use the standard Gaussian table:

![](../../03_Random%20variables%20and%20probability/Figs/StandardGuassianTable.png)

> [!TIP]
> **Hint**
>
>Standard deviation of wave elevation can be found as
>
>$$\sigma = \frac{1}{4}H_s$$



### B)
With a distribution of annual largest individual wave height $H_{1yr}$, is given  by:

$$F_{H_{1yr}}(h) = exp\lbrace-exp\lbrace-(\frac{h-\alpha}{\beta})\rbrace\rbrace$$

When we have this distribution fitted for the estimated extreme wave heights, both inherent uncertainties and epistemic uncertainties are included. 

*B1)* This distribution is a Gumbel distribution, which is widely used for describing the distribution of maximums. Could you explain about how can we find the parameters based on a very sufficient batch or data.

> [!TIP]
> **Hint**
>
> Refer to the properties of the distribution


*B2)* Could you tell what is the difference between aleatory uncertainty and epistemic uncertainty? 


*B3)* Could you specify which terms in this equation are carrying inherent uncertainty and which are associated with epistemic uncertainty?



### C) 
The figure below shows a road intersection. Cars driving to the north can only turn left when the light is green. The expected number of cars turning left is 2 per minute. The duration of red light for left turn is 60s. The waiting lane has a capacity of three cars. The fourth car will block the main north-going lane.

![](../../03_Random%20variables%20and%20probability/Figs/Example_road.png)
*C1)* Select a probabilistic model for the number of cars in the waiting lane. Specify the assumptions you make in this connection.

*C2)* What is the probability for blocking the main lane?


> [!TIP]
> **Hint**
>
>Think about this problem as a "number of time interval" problem.





---
# **Problem 2 - Joint distribution**

When we are having the design check to an offshore fish cage.
![[]]

We set $\lbrace H_s, T_p, U_c, \Theta_{wc}\rbrace$, as the important design parameters.
- $H_s$ is the significant wave height.
- $T_p$ is the peak period of wave.
- $U_c$ is the speed of ocean current.
- $\Theta_{wc}$ is the relative direction between the propagation between wave and current .

Now, we need to develop the joint distribution of the sea state. 
*1)* Can you derive the equations for this question? Which part would you guess can be simplified? ( can freely express your idea)



*2)* I got the answer from our TA, and you can try on conversation with the TA. Please also check the following answers, you can justify where you agree or do not agree. And you can start conversation to develop a solution.

> [!NOTE]
> **Quote**
>
> #### 🤖  Answer from TA: [OFF585 TA](https://poe.com/OFF585_trial_TA)
> 
> ---
>As the teaching assistant for the offshore structural safety course, I can provide the following guidance on developing the joint distribution of the sea state parameters for the design check of an offshore fish cage.
>
 The joint distribution of the sea state parameters ${H_s, T_p, U_c, \Theta_{wc}}$ can be expressed as:
$f_{H_s, T_p, U_c, \Theta_{wc}}(h_s, t_p, u_c, \theta_{wc}) = f_{H_s, T_p}(h_s, t_p) \cdot f_{U_c, \Theta_{wc}|H_s, T_p}(u_c, \theta_{wc}|h_s, t_p)$
>
>Here, $f_{H_s, T_p}(h_s, t_p)$ represents the joint long-term distribution of significant wave height $H_s$ and peak wave period $T_p$, which can be estimated from hindcast data using a bivariate distribution model, such as the Weibull-Weibull model.
>
>The conditional distribution $f_{U_c, \Theta_{wc}|H_s, T_p}(u_c, \theta_{wc}|h_s, t_p)$ represents the joint distribution of current speed $U_c$ and the relative direction between wave and current $\Theta_{wc}$, given the significant wave height $H_s$ and peak wave period $T_p$.
>
>Depending on the available data and the specific site conditions, this conditional distribution can be simplified. For example, if the current speed and direction are assumed to be independent of the wave parameters, then the conditional distribution can be factorized as:
>$f_{U_c, \Theta_{wc}|H_s, T_p}(u_c, \theta_{wc}|h_s, t_p) = f_{U_c}(u_c) \cdot f_{\Theta_{wc}}(\theta_{wc})$
>
>This simplification can be justified if the current characteristics are primarily driven by local bathymetry and circulation patterns, rather than being strongly coupled to the wave conditions. 
>
>The derivation of the joint distribution and the potential simplifications would depend on the available data and the specific modeling assumptions for the offshore fish cage design.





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



### B)
The over-turning moment $M on a jacket platform can be approximated as:

$$M = \alpha H^{\beta}$$

$H$ is the wave height, $\alpha$ and $\beta$ are known constraints.

![](../../03_Random%20variables%20and%20probability/Figs/Example_jacket_fortransform.png)

It is also known that the wave height H follows the Rayleigh distribution as below:

$$F_H(h) = 1-exp\lbrace-(\frac{h}{s})^2\rbrace; \hspace{0.28em} h\geq0$$

$s$ is a known constant. Find the cumulative density function (CDF) and probability density function (PDF) of $M$, $F_M(m)$ and $f_M(m)$. 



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



