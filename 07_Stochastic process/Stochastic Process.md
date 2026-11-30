 
![](Figs/Illustration_realizations.png)

---
# Review on co-variance

When we have two variables $X$ & $Y$, we can establish the covariance between the two variables as

$$\sigma_{XY} = COV[X,Y] = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} (x-\mu_X)  (y-\mu_Y) \hspace{0.28em}f_{XY}(x,y)\hspace{0.28em} dxdy = E[XY] - \mu_X \mu_Y$$

where

$$E[X] = \mu_X \hspace{0.28em}\hspace{0.28em} \text{as the expectancy of X}$$

$$E[Y] = \mu_Y \hspace{0.28em}\hspace{0.28em} \text{as the expectancy of Y}$$

# Cauchy-Schwarz inequality

The Cauchy-Schwarz inequality is a powerful tool for finding the boundary of inner products, of which detailed explanations and examples are found in [Cauchy–Schwarz inequality - Wikipedia](https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality)
In statistical analysis, Cauchy-Schwarz inequality can be used for finding the boundaries of coupled moments (a type of inner product). The very commonly applied inequality can be expressed as 

$$E[XY]^2 \leq E[X^2]E[Y^2] $$

The prove goes as follows: 
> [!TIP]
> **Prove**
>
>First, let's consider a function $g(t)$ defined as: $g(t) = E[(X + tY)²]$ Where $t$ is a real number, and $X$ and $Y$ are random variables.
>Since $g(t)$ is the expectation of a squared term, it must be non-negative for all real $t$, for all $t \in \mathbb{R}$.
>We can expand $f(t)$
>
>$$
>\begin{aligned}f(t) =& E[(X + tY)²] \\
>=& E[X^2 + t^2Y^2 + 2tXY] \\
>=& E[X^2] + E[t^2Y^2] + E[2tXY]\\
>=& E[X^2] + t^2E[Y^2] + 2tE[XY]\end{aligned}
>$$
>
>Now we consider a quadratic function of $t$ as $h(t)$. 
>
>$$h(t) = at^2+bt+c$$
>
>The discriminant of the quadratic function is found as $b^2-4ac$. 
>
>And if we would like the $h(t)$ to be always larger or equal to zero, the quadratic function should not have at most one root on the real number set $\mathbb{R}$. We should find the discriminant
>
>$$b^2-4ac\leq 0$$
>
>The same rule applies for the function 
>
>$$f(t) = E[X^2] + t^2E[Y^2] + 2tE[XY]$$
>
>This is a quadratic function with 
>
>$$
>\begin{aligned}a =& E[Y^2]\\
>b=&  2E[XY]\\
>c=& E[X^2] \end{aligned}
>$$
>
>And if $f(t)$ is not less than zero, we should find
>
>$$4E[XY]^2 - 4E[Y^2]E[X^2] \leq 0$$
>
>being
>
>$$E[XY]^2 - E[Y^2]E[X^2] \leq 0$$
>
>---
>As a summary, since it is true for  $g(t) = E[(X + tY)²]$ with any  $t \in \mathbb{R}$ that $g(t)$ being non-negative, the condition 
>
>$$E[XY]^2 - E[Y^2]E[X^2] \leq 0$$
>
>should be satisfied, as what we have found finally. 




# Boundaries of covariance

Cauchy-Schwarz inequality in statistical analysis is  found as

$$E[XY]^2 \leq E[X^2]E[Y^2] $$

We can further have 

$$Cov[X,Y] = E[(X-E[X])(Y-E[Y])]$$

If we take the square to each sides, we have

$$Cov[X,Y]^2 = E[(X-E[X])(Y-E[Y])]^2 \leq E[(X-E[X])^2]E[(X-E[Y])^2]$$

as what we have in the Cauchy-Schwarz inequality.
And we review on the formulation of variance,

$$Var[X] = E[(X-E[X])^2] = E[(X-\mu_X)^2]$$

$$Var[Y] = E[(Y-E[Y])^2] = E[(Y-\mu_Y)^2]$$

Then, the equality yields

$$
\begin{aligned}Cov[X,Y]^2 =& E[(X-E[X])(Y-E[Y])]^2 \leq E[(X-E[X])^2]E[(X-E[Y])^2]\\
Cov[X,Y]^2 =& E[(X-E[X])(Y-E[Y])]^2 \leq Var[X]Var[Y]\end{aligned}
$$

We can have

$$Cov[X,Y]^2 \leq Var[X]Var[Y]$$

And if we take away the square, we can have

$$-\sqrt{Var[X]Var[Y]} \leq Cov[X,Y] \leq \sqrt{Var[X]Var[Y]}$$

Or we note

$$-Std[X]Std[Y] \leq Cov[X,Y] \leq Std[X]Std[Y]$$

$$-\sigma_X \sigma_Y \leq Cov[X,Y] \leq \sigma_X \sigma_Y$$



And the correlation coefficient should be within the boundary $[-1,1]$

$$ -1\leq \rho_{XY} = \frac{Cov[X,Y]}{\sigma_X \sigma_Y } \leq 1$$



---
# **1. Introduction to stochastic process and definitions**

### Stochastic process

A family of stochastic variables, where the stochastic variables are used for describing the development in time/space of a stochastic phenomenon.

$X(t):$ similar to the notation used in [[Random Variables]] , we use capital letters to note the stochastic process with respect to the variable $X$.  $t$, for example, is the time variation.

$x(t),\hspace{0.28em}\hspace{0.28em} x_j(t)\hspace{0.28em}\hspace{0.28em}(j=1,2,...,m)$ : We use lower-case letters to denote the realizations of the stochastic process  $X(t)$.

> [!TIP]
> **Hint**
>
>For example, we can have
>- $x_1(t)$ as a realization of $X(t)$ at any time or time step.
>- $x_2(t)$ as a realization of $X(t)$ at any time or time step.
>- $x_3(t)$ as a realization of $X(t)$ at any time or time step.
>- ...
>This is shown in the figure below.


![](Figs/Example_realizations.png)

> [!CAUTION]
> **Caution**
>
>Along the axis of time, each realization varies against the time. 
>If we look at each realization at the same time, different values may appear.


### Ensemble averages

we consider a case $X(t)$ is a stochastic process that is varying against time. And we take the time slice as

$$
\begin{aligned}
&X(t=t_1) \rightarrow X^{(1)}\\
&X(t=t_2) \rightarrow X^{(2)}\\
&...\\
&X(t=t_n) \rightarrow X^{(n)}
\end{aligned}
$$

when we have $n$ time slices. Each slice that describe many realisations is called an ensemble. And each ensemble has a probability distribution, where some values may appear often and others are hardly to be observed. 

We note the collection of these time slices as

$$\lbrace X\rbrace = \lbrace X^{(1)}, X^{(2)}, X^{(3)},..., X^{(n)}\rbrace$$

The 1st order PDF at a given time step can be noted as 

$$
\begin{aligned}
&f_{X(t_1)}(\hspace{0.28em}x(t_1)\hspace{0.28em}) = f_{\lbrace X\rbrace}(x^{(1)}; t_1)\\
&f_{X(t_2)}(\hspace{0.28em}x(t_2)\hspace{0.28em}) = f_{\lbrace X\rbrace}(x^{(2)}; t_2)\\
&...\\
&f_{X(t_n)}(\hspace{0.28em}x(t_n)\hspace{0.28em}) = f_{\lbrace X\rbrace}(x^{(n)}; t_n)
\end{aligned}
$$

The 2nd order PDF is obtained by finding the joint probability density at dual time steps

$$
\begin{aligned}
&f_{X(t_1)X(t_2)}(\hspace{0.28em}x(t_1),x(t_2)\hspace{0.28em}) = f_{\lbrace X\rbrace}(x^{(1)},x^{(2)}; t_1,t_2)\\
&f_{X(t_2)X(t_3)}(\hspace{0.28em}x(t_2),x(t_3)\hspace{0.28em}) = f_{\lbrace X\rbrace}(x^{(2)},x^{(3)}; t_2,t_3)\\
&...\\
&f_{X(t_{n-1})X(t_{n})}(\hspace{0.28em}x(t_{n-1}),x(t_n)\hspace{0.28em}) = f_{\lbrace X\rbrace}(x^{(n-1)},x^{(n)};t_{n-1}, t_n)
\end{aligned}
$$

If we have $nth$ order PDF, it can be noted as

$$
f_{X(t_1)X(t_2)...X(t_n)}(\hspace{0.28em}x(t_1),x(t_2),...,x(t_n)\hspace{0.28em}) = f_{\lbrace X\rbrace}(x^{(1)},x^{(2)},...,x^{(n)}; t_1,t_2,...,t_n)
$$



### Stationary process

> [!TIP]
> **Hint**
>
>- We focus on the stochastic process varying against time in this context.
>- **''Stationary"** refers to the probability distributions, not the samples. 



For a stochastic process, if the probability distributions obtained for the ensemble does not depend on absolute time, this stochastic process is called a **stationary process**.

> [!NOTE]
> **Question**
>
>How to define *'does not depend on absolute time'* ?

Firstly, if the probability distribution does not depend on time for any ensemble, the 1st order probability density function should be equal for any ensemble.

$$f_{\lbrace X\rbrace}(x^{(1)}; t_1) = f_{\lbrace X\rbrace}(x^{(2)}; t_2) = ... f_{\lbrace X\rbrace}(x^{(n)}; t_n)$$

![|500](Figs/Example_1stPDF.png)


And then, for any time interval, which can be defined as $\tau = t_j- t_i$ for any $i,j \in n$ and $j>i$ , the joint probability density function should be equal.

For second order PDFs,

$$
\begin{aligned}
&f_{\lbrace X\rbrace}(x^{(1)},x^{(2)}; t_1,t_2) = f_{\lbrace X\rbrace}(x^{(1)},x^{(2)}; \tau = t_2-t_1)\\
&f_{\lbrace X\rbrace}(x^{(2)},x^{(3)}; t_2,t_3) = f_{\lbrace X\rbrace}(x^{(2)},x^{(3)}; \tau = t_3-t_2)\\
&...\\
&f_{\lbrace X\rbrace}(x^{(n-1)},x^{(n)};t_{n-1}, t_n) = f_{\lbrace X\rbrace}(x^{(n-1)},x^{(n)};\tau = t_n-t_{n-1})
\end{aligned}
$$


![](Figs/Example_2ndPDF.png)



And for higher order PDFs,

$$
\begin{aligned}
&f_{\lbrace X\rbrace}(x^{(1)},x^{(2)},...,x^{(n)}; t_1,t_2,...,t_n) \\
&= f_{\lbrace X\rbrace}(x^{(1)},x^{(2)},...,x^{(n)};\hspace{0.28em} \tau = t_2-t_1, t_3-t_1, ...,t_j-t_i, ...,t_n-t_1 )
\end{aligned}
$$

Based on these annotations, we classify the stationary process into strong stationarity and weak stationarity.
- **Strong stationarity:** If $nth$ order PDF can be obtained, and we found  $1st,2nd,...nth$ PDFs are independent of time. The process can be called as strong stationary process. Or we say, the stochastic process is of strong stationarity.
- **Weak stationarity:** If $nth$ order PDF can be obtained, and we found  $1st,2nd$  PDFs are independent of time. The process can be called as strong stationary process. Or we say, the stochastic process is of strong stationarity.

![|560](Figs/Example_wayneGraph.png)


> [!NOTE]
> **Note**
>
>Usually, if the condition for weak stationarity is satisfied by a stochastic process, we just call it a stationary process, since the condition for strong stationarity is over strict sometimes.
>
>Definition can be further checked in [Stationary process - Wikipedia](https://en.wikipedia.org/wiki/Stationary_process)


If a stochastic process can be deemed as **stationary**, we can have
- The mean of the process is independent of time.

$$E[X(t)] = \int_{-\infty}^{\infty} xf_X(x)dx = \mu_x$$

- The variance of the process is independent of time.

$$Var[X(t)] = \int_{-\infty}^{\infty} (x-\mu_x)^2f_X(x)dx = \sigma_x^2$$

These averages are constant over time, if we assume a process to be stationary. 

Finally, we found that, if a time varying process $X(t)$ is assumed to be stationary, it is no more dependent on time. We can hereby associate this with the characteristics of random variables that are discussed in the chapter of [[Random Variables]]. 



### Ergodic process

**Ergodic** process is one special type of stationary process.
**Ergodicity** means that one single realization of a stochastic process is representative for the stochastic process. This allows us to use one realization for obtaining the mean and variance of the process. The **ergodicity** is more strictly defined than the *strong stationarity* is.





---
# **2. Correlation Functions for Stochastic Processes**

### Auto-correlation function

The auto-correlation function for a stochastic process $X(t)$ is defined as the average value of the product $x(t)x(t+\tau)$. This is to find out the relationship between different time. We note:

$$R_{XX} (\tau) = E[x(t) x(t+\tau)] $$

And for a ==stationary== process, we can note

$$E[X(t)] = E[X(t+\tau)]$$

And

$$\sigma_X^2 = Var[X(t)] = Var[X(t+\tau)]$$

we can treat  the covariance between $X(t)$ and $X(t+\tau)$. 

$$
\begin{aligned}Cov[X(t), X(t+\tau)] =& E[X(t)X(t+\tau)] - E[X(t)]E[t+\tau] \\
=& E[X(t)X(t+\tau)] - E[X(t)]^2\\
=& E[X(t)X(t+\tau)] - \mu_X^2\\
=& R_{XX} (\tau) - \mu_X^2
\end{aligned}
$$

Another important concept is the **correlation coefficient**, this is defined as

$$\rho_{XX} = \frac{Cov[X(t), X(t+\tau)] }{\sigma_X^2} = \frac{E[\lbrace x(t)-\mu_X\rbrace\lbrace x(t+\tau)-\mu_X\rbrace]}{\sigma_X^2} = \frac{R_{XX}(\tau)-\mu_X^2}{\sigma_X^2}$$


> [!IMPORTANT]
> **Important**
>
>1. $R_{XX} (\tau) =E[X(t)X(t+\tau)]$ is an even function of $\tau$
>
> $$
> \begin{aligned}R_{XX} (\tau) = &E[X(t)X(t+\tau)] \\
> \\
> &\textrm{if we have} \hspace{0.28em} t = t'-\tau \\
> = &E[X(t'-\tau)X(t')]\\
> = & E[X(t')X(t'-\tau)] \\
> = & R_{XX}(-\tau)
> \end{aligned}
> $$
> 
>2. if mean of $X(t)$ is $\mu_X$ and variance is $\sigma^2_X$
>
>$$R_{XX}(0) = \sigma_x^2 + \mu_x^2 = E[X(t)^2]$$
>
>	This can be proved by
>	We have
>
>$$Var[X(t)] = Var[X(t+\tau)]= \sigma_X^2 $$
>
>$$E(X(t)] = E[X(t+\tau)] = \mu_X$$
>
>	And we can expand the expression of the variance $Var[X(t)]$ as
>
>$$
>\begin{aligned}Var[X(t)] =& E[(X(t)-\mu_X)^2] \\
>= &E[X^2(t)] - \mu_X^2\\
>= & R_{XX}(0) - \mu_X^2
>\end{aligned}
>$$
>
>Then, we have
>
>$$R_{XX}(0) = \sigma_X^2 + \mu_X^2 = E[X(t)^2]$$
>
>3. According to $R_{XX}(0) = \sigma_X^2 + \mu_X^2$, we can infer
>
>$$R_{XX}(0) \geq 0$$


> [!IMPORTANT]
> **Important**
>
>4. $R_{XX}(\tau) \leq R_{XX}(0)$
>[Cauchy–Schwarz inequality - Wikipedia](https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality)
>We have the prove for $-\sigma_X \sigma_Y \leq Cov[X,Y] \leq \sigma_X \sigma_Y$. And we can get
>
>$$-\sigma_X^2 \leq Cov[X(t), X(t+\tau)] \leq \sigma_X^2$$
>
>Since $R_{XX} (t,\tau) - \mu_X^2$
>
>$$-\sigma_X^2 \leq R_{XX} (\tau) - \mu_X^2\leq \sigma_X^2$$
>
>$$\mu_X^2-\sigma_X^2 \leq R_{XX} (\tau) \leq \mu_X^2+\sigma_X^2$$
>
>5. When $\tau \rightarrow \infty$, most stochastic process will be uncorrelated, that is $\rho\rightarrow 0$, thus,
>
>	$$R_{XX}(\tau\rightarrow \infty) \rightarrow \mu_X^2$$
>



> [!NOTE]
> **Example**
>
>Given a sine wave function, 
>
>$$\zeta = \zeta_a sin(\omega t + \epsilon)$$
>
>We can set 
>
>$$
>\begin{aligned}\zeta_a =& 1 \hspace{0.28em}\hspace{0.28em}\text{(as the amplitude)}\\
>\omega =& 2\pi \cdot 0.1 \hspace{0.28em}\hspace{0.28em}\text{(as the angular frequency)}\\
>\epsilon =& rand(0,1) \cdot 2\pi \hspace{0.28em}\hspace{0.28em}\text{ (as the random phase radius)}
>\end{aligned}
>$$
>
>we find the auto-correlation of it.

The conversion from a sine wave time series to its auto-correlation can be demonstrated as follows

![](Figs/Example_autoCorre_sineWave.png)




### Cross-correlation function

The cross-correlation function between two different stationary stochastic processes $X(t)$ and $Y(t)$ is defined as 

$$
\begin{aligned}R_{XY}(\tau) = E[X(t)Y(t+\tau)]\\
R_{YX}(\tau) = E[Y(t)X(t+\tau)]\end{aligned}
$$

> [!NOTE]
> **Question**
>
>Is $R_{XY}(\tau) = R_{YX}(\tau)$ true?

Prove:

$$
\begin{aligned}
R_{YX}(\tau) &= E[Y(t)X(t+\tau)]\\
\\
&\textrm{let} \hspace{0.28em}t= t'-\tau\\
R_{YX}(\tau) &= E[Y(t'-\tau)X(t')]\\
&=E[X(t')Y(t'-\tau)]\\
\\
&\textrm{for any} \hspace{0.28em}t'\\
R_{XY}(-\tau) &= E[X(t')Y(t'-\tau)]\\
R_{YX}(\tau) &= R_{XY}(-\tau)
\end{aligned}
$$

> [!IMPORTANT]
> **Important**
>
>1. $R_{YX}(\tau) = R_{XY}(-\tau)$
>2. $-\sigma_X\sigma_Y + \mu_X\mu_Y  \leq R_{XY}(\tau) \leq \sigma_X\sigma_Y + \mu_X\mu_Y$
>3. $R_{XY}(\tau\rightarrow \infty) \rightarrow \mu_X\mu_Y, R_{YX}(\tau\rightarrow \infty) \rightarrow \mu_Y\mu_X$
>


