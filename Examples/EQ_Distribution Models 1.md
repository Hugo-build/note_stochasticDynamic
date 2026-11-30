 

---
# **Poisson distribution**

The Poisson distribution denotes the number of event happens within a time interval.
The Poisson distribution can be developed as 

$$P(X=k; \lambda) = \frac{\lambda^k e^{-\lambda}}{k!}$$

> [!NOTE]
> **Question**
>
>5 is the annual average number of ship collision accident near a harbor location. What is the probability of exceeding 10 such events per year?
>

> [!TIP]
> **Solution**
>
>5 is the annual average number of ship collision maritime accident  close to a harbor location. And we set the Poisson distribution as
>
>$$P(X=k) = \frac{5^k e^{-5}}{k!}$$
>
>Then, 
>
>$$P(X>10)= 1- P(X<=10)= 1-\sum_{k=0}^{10}\frac{5^{k} e^{-5}}{k!} = 1- 0.986305 = 0.013695$$






> [!NOTE]
> **Question**
>
>For the maritime accident such as ship collision close to a harbor location, a 100-year returned ship collapse event can be deemed as a very severe asset loss event. (i) What is the probability of no such 100-year returned event ==per year==? (ii) What is the probability of having at least once that kind of 100-year event in a year? (iii) What is the probability of having that kind of 100-year event in 3-hour duration?

> [!TIP]
> **Solution**
>
>For a 100-year returned event, 0.01 is the  average number ship collapse accident per year. And we set the Poisson distribution as
>
>$$P(X_{100y}=k \hspace{0.28em}\text{per year}) = \frac{0.01^k e^{-0.01}}{k!}$$
>
>Then, 
>
>$$P(X_{100y}=0 \hspace{0.28em}\text{per year})= \frac{0.01^{0} e^{-0.01}}{0!} = 0.99 $$
>
>$$
>\begin{aligned}P(X_{100y}>0 \hspace{0.28em}\text{per year})= 1 - P(X\leq 0 \hspace{0.28em}\text{per year}) \\
>= 1- P(X=0 \hspace{0.28em}\text{per year}) = 1- 0.99 = 0.01\end{aligned}
>$$
>
>For a   100-year returned event, 0.01/2920 is the average number ship collapse maritime accident per 3-hour interval, since we have ==$365\times8 = 2920$== 3-hour time intervals per year.
>
>$$P(X_{100y}=k \hspace{0.28em}\text{per 3 hours}) = \frac{(0.01/2920)^k e^{-0.01/2920}}{k!}$$
>
>$$P(X_{100y}=0 \hspace{0.28em}\text{per 3 hours}) = 0.9999965 $$
>
>$$
>\begin{aligned}P(X_{100y}>0 \hspace{0.28em}\text{per 3 hours})= 1 - P(X_{100y}\leq 0 \hspace{0.28em}\text{per 3 hours}) \\
>= 1- P(X_{100y}=0 \hspace{0.28em}\text{per 3 hours}) = 1- 0.9999965 = 3.4\times 10^{-6}\end{aligned}
>$$
>
>The other way of thinking about this:
>
>$$P(X_{100y}>0 \hspace{0.28em}\text{per 3 hours}) = 1-\frac{(0.01/2920)^0 e^{-0.01/2920}}{0!} = 1- e^{-0.01/2920}$$
>
>We have, for small value of $\epsilon$:
>
>$$1-e^\epsilon = \epsilon$$
>
>Therefore, for $\epsilon=-0.01/2920$, which is a very small value, we have
>
>$$P(X_{100y}>0 \hspace{0.28em}\text{per 3 hours}) =1-e^{-0.01/2920} = 0.01/2920 = P(X_{100y}>0 \hspace{0.28em}\text{per year})/2920$$





> [!NOTE]
> **Question (optional)**
>
>Consider the likelihood of a 10000-year returned event $X_{10000y}$ happened in 3 hours? And for 1-hour duration?




---
# **Normal/Gaussian Distribution**


The PDF of a Gaussian distribution can be found as 

$$f_X(x)  = \frac{1}{\sigma\sqrt{2 \pi}} exp\lbrace-\frac{1}{2}(\frac{x-\mu}{\sigma})^2\rbrace$$

For a standard Gaussian distribution $Z=\frac{X-\mu}{\sigma}$

$$f_Z(z)  = \frac{1}{1\cdot \sqrt{2 \pi}} exp\lbrace-\frac{1}{2}(\frac{z}{1})^2\rbrace$$

The lookup table for the standard Gaussian distribution can be found as

![](../03_Random%20variables%20and%20probability/Figs/StandardGuassianTable.png)


> [!NOTE]
> **Question**
>
> We have the dynamic roll motions for a floating vessel in [deg] under a given sea state follows a Gaussian distribution.
> The mean of the roll motions is 0.4 [deg] and the standard deviation is 0.5[deg]. Now we need to find out the probability that the roll motion exceeds 5 [deg]. Is the chance of exceeding 5 [deg] larger or smaller than 0.001?

> [!TIP]
> **Solution**
>
>We are going to find out 
>
>$$ P(X>5) = P(\frac{Z-0.4}{0.5} >5)$$
>
>if we transform the Normal distribution in $X$ space to the standard Normal distribution in $Z$ space.
>
>And for $P(\frac{Z-0.4}{0.5} >5)$, it is equivalent to 
>
>$$P(Z >5\ast0.5 +0.4) = 1- P(Z \leq5\ast0.5 +0.4) = 1- P(Z\leq 2.9)$$
>
>According to the lookup table for standard Gaussian distribution, 
>
>$$P(Z\leq 2.9) = F_Z(z=2.9) = 1-F_Z(z=-2.9) = 1-0.0019 = 0.9981$$
>
>And we have 
>
>$$P(X>5) = 1- P(Z\leq 2.9) = 1-0.9981 =0.0019 > 0.001$$


