

![|550](Figs/correlation-plot-r.png)

(Source: [Correlation Plot in R] (r-coder.com)](https://r-coder.com/correlation-plot-r/))

# Review on concepts

**Moments**

$n th$ Moment:

$$\mu_X^{(n)} = \int_{-\infty}^{+\infty} x^n f_X(x) dx$$

Expected value (Expectancy) (1st order moment):

$$\mu_X = \mu_X^{(1)} = E[X] = \int_{-\infty}^{+\infty} x f_X(x) dx$$

Central moment:

$$\bar\mu_X^{(n)} = \int_{-\infty}^{+\infty} (x-\mu_X)^n f_X(x) dx$$

$$\bar\mu_X = \bar\mu_X^{(1)} = \int_{-\infty}^{+\infty} (x-\mu_X) f_X(x) dx = \int_{-\infty}^{+\infty} x f_X(x) dx -\int_{-\infty}^{+\infty}  \mu_X f_X(x) dx = \mu_X - \mu_X = 0$$



---
# **1. Coupled moments of several variables**

#### Couple moments of two variables

The coupled moment of $(n+m)th$ order for the stochastic variables $X$ & $Y$ are defined as:

$$\mu_{XY}^{(n)+(m)} = E[X^n Y^m]$$

The calculation way is 

$$\mu_{XY}^{(n)+(m)} = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} x^n  y^m \hspace{0.28em}f_{XY}(x,y)\hspace{0.28em} dxdy$$

The coupled central moments are given as:

$$\bar\mu_{XY}^{(n)+(m)} = E[(X-\mu_X)^n (Y-\mu_Y)^m] = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} (x-\mu_X)^n  (y-\mu_Y)^m \hspace{0.28em}f_{XY}(x,y)\hspace{0.28em} dxdy$$




---
# **2. Covariance**

#### Concepts
With the coupled central moments given as:

$$\bar\mu_{XY}^{(n)+(m)} = E[(X-\mu_X)^n (Y-\mu_Y)^m] = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} (x-\mu_X)^n  (y-\mu_Y)^m \hspace{0.28em}f_{XY}(x,y)\hspace{0.28em} dxdy$$

We can obtain the covariance by setting $n = 1, m = 1$

$$\bar\mu_{XY}^{(1)+(1)} = E[(X-\mu_X)^1 (Y-\mu_Y)^1] = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} (x-\mu_X)^1  (y-\mu_Y)^1 \hspace{0.28em}f_{XY}(x,y)\hspace{0.28em} dxdy$$

We re-define the notation

$$\sigma_{XY} = COV[X,Y] = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} (x-\mu_X)  (y-\mu_Y) \hspace{0.28em}f_{XY}(x,y)\hspace{0.28em} dxdy$$

In the equation,

$$\int_{-\infty}^{\infty}\int_{-\infty}^{\infty} (x-\mu_X)  (y-\mu_Y) \hspace{0.28em}f_{XY}(x,y)\hspace{0.28em} dxdy = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} (xy -y\mu_X - x\mu_Y +\mu_X \mu_Y) \hspace{0.28em}f_{XY}(x,y)\hspace{0.28em} dxdy$$

And we can separate it as

$$
\begin{align}
\int_{-\infty}^{\infty}\int_{-\infty}^{\infty} xy\hspace{0.28em}\hspace{0.28em}f_{XY}(x,y) dxdy -
\int_{-\infty}^{\infty}\int_{-\infty}^{\infty}y\mu_X \hspace{0.28em}f_{XY}(x,y) dxdy - \\
\int_{-\infty}^{\infty}\int_{-\infty}^{\infty}x\mu_Y \hspace{0.28em}f_{XY}(x,y) dxdy +
\int_{-\infty}^{\infty}\int_{-\infty}^{\infty}\mu_X \mu_Y \hspace{0.28em}f_{XY}(x,y)dxdy
\end{align}
$$

In this expression, the *first integral* 

$$\int_{-\infty}^{\infty}\int_{-\infty}^{\infty} xy\hspace{0.28em}\hspace{0.28em}f_{XY}(x,y) dxdy = \mu_{XY}^{(1)+(1)} = E[X,Y]$$

The *second integral*

$$
\begin{align}
\int_{-\infty}^{\infty}\int_{-\infty}^{\infty}y\mu_X \hspace{0.28em}f_{XY}(x,y) dxdy \\
=\int_{-\infty}^{\infty}y \left[\int_{-\infty}^{\infty}\mu_X \hspace{0.28em}f_{XY}(x,y) dx \right]dy\\
= \int_{-\infty}^{\infty}y \mu_X \left[\int_{-\infty}^{\infty}\hspace{0.28em}f_{XY}(x,y) dx \right]dy  \\
=\int_{-\infty}^{\infty}y \mu_X \left[f_{Y}(y)  \right]dy\\
=\mu_X \int_{-\infty}^{\infty}y f_{Y}(y)  dy\\
=\mu_X \mu_Y
\end{align}
$$

Following the same deduction way, we can get the *third integral* as 

$$\int_{-\infty}^{\infty}\int_{-\infty}^{\infty}x\mu_Y \hspace{0.28em}f_{XY}(x,y) dxdy = \mu_X \mu_Y$$

Lastly, the *fourth integral* goes as

$$\int_{-\infty}^{\infty}\int_{-\infty}^{\infty}\mu_X \mu_Y \hspace{0.28em}f_{XY}(x,y)dxdy = \mu_X \mu_Y \int_{-\infty}^{\infty}\int_{-\infty}^{\infty}\hspace{0.28em}f_{XY}(x,y)dxdy = \mu_X \mu_Y$$

We can further have

$$\sigma_{XY} = COV[X,Y] = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} (x-\mu_X)  (y-\mu_Y) \hspace{0.28em}f_{XY}(x,y)\hspace{0.28em} dxdy = E[XY] - \mu_X \mu_Y$$

Or we note:

$$\sigma_{XY} = COV[X,Y] = E[XY] - \mu_X \mu_Y = E[XY] - E[X]E[Y]$$

> [!TIP]
> **Hint**
>
>Marginal distribution:
>
>$$\int_{-\infty}^{\infty}\hspace{0.28em}f_{XY}(x,y) dx = f_{Y}(y)$$
>
>$$\int_{-\infty}^{\infty}\hspace{0.28em}f_{XY}(x,y) dy = f_{X}(x)$$
>
>Integration over all variables:
>
>$$\int_{-\infty}^{\infty}\int_{-\infty}^{\infty}\hspace{0.28em}f_{XY}(x,y)dxdy = 1$$

> [!IMPORTANT]
> **Important**
>
>Circumstance when $COV[X,Y] = 0$
>In the expression of $COV[X,Y]$, if
>
>$$COV[X,Y] = E[XY] - E[X]E[Y] = 0$$
>
>we have
>
>$$E[XY] = E[X]E[Y]$$
>
>And we have
>
>$$\int_{-\infty}^{\infty}\int_{-\infty}^{\infty} xy\hspace{0.28em}\hspace{0.28em}f_{XY}(x,y) dxdy = \int_{-\infty}^{\infty}x f_{X}(x)  dx\int_{-\infty}^{\infty}y f_{Y}(y)  dy$$
>
>We re-organize the left of the equation a bit
>
>$$\int_{-\infty}^{\infty}x \left[\int_{-\infty}^{\infty} y\hspace{0.28em}\hspace{0.28em}f_{XY}(x,y) dy\right]dx  = \int_{-\infty}^{\infty}x f_{X}(x)  dx\int_{-\infty}^{\infty}y f_{Y}(y)  dy$$
>
>And we re-organize the right of the euqation
>
>$$\int_{-\infty}^{\infty}x \left[\int_{-\infty}^{\infty} y\hspace{0.28em}\hspace{0.28em}f_{XY}(x,y) dy\right]dx  = \int_{-\infty}^{\infty}x \left[\int_{-\infty}^{\infty}y\hspace{0.28em}f_{X}(x)  f_{Y} (y)  dy \right]dx$$
>
>And we can find for any $x$ values and $y$ values, the necessary condition to make the equation hold is that
>
>$$f_{XY}(x,y) = f_{X}(x)f_{Y}(y) $$
>
>This yields that the two variables are independent from each other. If not we can only write
>
>$$f_{XY}(x,y) = f_{X|Y}(x)f_{Y}(y) =  f_{Y|X}(y)f_{X}(x)$$
>


> [!NOTE]
> **Question**
>
> Why do we need such a definition?
> We need to be able to measure the relationship between variables. And covariance is the measure tool.
> $COV[X,Y]>0$ is telling that there is a "positive relationship" between $X$ and $Y$ 
> (*e.g.* height & shoe size of a person).
> $COV[X,Y]<0$ is telling that there is a "negative relationship" between $X$ and $Y$ 
> (*e.g.* age of care & value of a car). 
> $COV[X,Y] = 0$, means that $X$ and $Y$ are independent from each other. (*e.g.* shoe size of a person & value of a car **(! maybe there is but seems to be no relationship)**). 

> [!NOTE]
> **Note**
>
> Some rules go as
> Expectancy of a constant is itself
>
> $$E[c] = c$$
>
> Expectancy of a linear equation equals to the Expectancy of a variable multiplied by a constant plus a constant
>
> $$E[cX] = cE[X]$$
>
> $$E[a+bX] = a+bE[X]$$
>
> $$E[g_1(X) + g_2(X)] = E[g_1(X)] + E[g_2(X)]$$



---
# **Moments of Linear Combinations**

Previously we know for the expectancy,

$$E[c] = c$$

$$E[cX] = c E[X]$$

$$E[a+bX] = a+bE[X]$$

$$E[g_1(X) + g_2(X)] = E[g_1(X)]+E[g_2(X)]$$

$$E[aX_1 + b X_2] = aE[X_1] + aE[X_2]$$

And for the variance,

$$Var[c]=0$$

$$Var[cX]=c^2Var[X]$$

$$Var[a+bX]=b^2Var[X]$$

We further have:

$$Var[aX_1+bX_2] = a^2Var[X_1] + b^2Var[X_2] + 2ab\hspace{0.28em}cov(X_1, X_2)$$

> [!TIP]
> **Prove**
>
>$$
>\begin{aligned}Var[aX_1+bX_2] =& E[(aX_1+bX_2)^2] - E[(aX_1+bX_2)]^2\\
>=&E[(aX_1)^2+(bX_2)^2 + 2abX_1X_2] - E[(aX_1+bX_2)]^2\\
>=&E[(aX_1)^2]+E[(bX_2)^2] + E[2abX_1X_2] - (E[aX_1]+E[bX_2])^2\\
>\\
>=& a^2E[X_1^2] + b^2E[X_2^2] + 2abE[X_1X_2] -\\
>&a^2E[X_1]^2 - b^2E[X_2]^2 -2ab E[X_1]E[X_2]\\
>\\
>=& a^2(E[X_1^2]-E[X_1]^2) + b^2(E[X_2^2]-E[X_2^2])\\
>& -2ab(E[X_1X_2] - E[X_1]E[X_2])\\
>\\
>=&a^2Var[X_1] + b^2Var[X_2] + 2ab\hspace{0.28em}cov(X_1, X_2)\end{aligned}
>$$

If $X_1$ and $X_2$ are un-correlated, or we say, they are independent from each other.

$$cov(X_1, X_2) = 0$$

And we have 

$$Var[aX_1+bX_2] = a^2Var[X_1] + b^2Var[X_2] $$




---
# **3. Correlation Coefficient**

The covariance goes as 

$$\sigma_{XY} = COV[X,Y] = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty}(x-\mu_X)(y-\mu_Y)f_{XY}(x,y)dxdy$$

The correlation coefficient between the variables $X$ and $Y$ is defined by

$$\rho_{XY} = \frac{COV[XY]}{\lbrace Var[X]Var[Y]\rbrace^{\frac{1}{2}}}$$

And 

$$-1\leq \rho_{XY} \leq 1$$

This correlation tells the degree of linear relationship between $X$ and $Y$.


### Empirical Correlation

We take random variables: $X$ with a sample $\lbrace x_1, x_2, ... x_n\rbrace$; $Y$ with a sample $\lbrace y_1, y_2, ... y_n\rbrace$. 

The sample mean can be found as

$$\bar{x} = \frac{1}{n}\sum_{i=1}^{n}(x_i-\bar x)^2$$

The sample variance can be found as

$$s^2_{X} = \frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar x)^2$$

$$s^2_{Y} = \frac{1}{n-1}\sum_{i=1}^{n}(y_i-\bar y)^2$$

The covariance:

$$S_{XY} = \frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar x)(y_i-\bar y)$$

The empirical correlation can be found as

$$r = \frac{S_{XY}}{\sqrt{s_X^2 s_Y^2}} = \frac{\frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar x)(y_i-\bar y)}{\sqrt{\frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar x)^2 \cdot \frac{1}{n-1}\sum_{i=1}^{n}(y_i-\bar y)^2}}$$



### Example of correlation coefficient

##### Example (1)

![](Figs/Example_CorrelationSample.png)


The example of how samples are distributed under different *correlation coefficients* are shown as follows.

![|400](Figs/Example_CorrelationSample2.png)



##### Example (2)

Source: (Xing, 2021, A Conceptual Large Autonomous Subsea Freight-Glider for Liquid CO2 Transportation, https://doi.org/10.1115/OMAE2021-61924) 

A design of the subsea glider is shown below.

![](Figs/Example_subseaGlider.png)


Design parameters include:

![](Figs/Screenshot%202024-09-16%20at%2011.26.53.png)
 
 Some of them shows distinct correlations. 