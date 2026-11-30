

# **1. Motivation**

An important task within probability theory is to determine the probability density for functions of stochastic variables.

We have a general format of such a question:
> [!NOTE]
> **Example**
>
> *Known*: 
> $X$ is a random variable with known distribution, $F_X(x)$. Another variable, $Y$, is related to $X$ and can be expressed a function of $X$, 
>
> $$Y=g(X)$$
>
> *Question:*
> How to find the probabilistic distribution of $Y$?
> 


> [!TIP]
> **Tip**
>
>For a probability function $F_X(x)$, we use Capital letters (eg. $X$) to represent the variable as a convention. And it is put at the footnote of the function $F_X()$. We use lower-case letters (eg. $x$) to represent the value input to the function. 
>
>For a function that connects variables (eg. $X$ & $Y$), we use Capital letters as a convention.
>
>$$Y = g(X)$$
>
>However, it is also supported to use lower-case letters (eg. $x$ & $y$)
>
>$$y = g(x)$$
>
>When we solve the differentiation of $y$ over $x$, we use lower-case letters as a convention.
>
>$$\frac{dy}{dx} = \frac{d\hspace{0.28em}g(x)}{dx} = g´(x)$$



---
# **2. Functions of a single variable**


| **Study Cases**                                |
| ---------------------------------------------- |
| Case 1: Increasing function for converting CDF |
| Case 2: Decreasing function for converting CDF |
| Case 3: Increasing function for converting PDF |
| Case 4: Decreasing function for converting PDF |
| Case 5: Non one-to-one case for CDF            |


### Case 1: Increasing function for CDF

The function which bonds the two variables $X$ and $Y$ can be formed as 

$$Y = g(X)$$

where the stochastic variable $X$ is the input, and $Y$ is the output. The inverse can be written as 

$$X = g^{-1}(Y)$$

Now, we need to consider our ==first case==, a function where $Y$ is homogeneously increasing over the domain of definition of $X$, or we call $g(X)$ is an increasing function.

The hand note is provided as a practice for drawing the map about finding $F_Y(y)$
*Hand Note:*
![](Figs/IncreadingCDF.png)


We use an example to understand this better.

> [!NOTE]
> **Question**
>
>*Example Question 1:*
>	A Example is that
>	 We have a function $g(x)$
>
>	 $$Y = a X^2, (a>0, X>o)$$
>
>	 We also have a distribution of variable $X$
>
>	 $$F_X(x) = 1-\exp\lbrace-(\frac{x}{\rho})^2\rbrace$$
>
>	 We are now wondering about if we can find the expression of $F_Y(y)$
>	 And how about PDF function $f_Y(y)$

*Hand Note Solution:*
![](Figs/Example_increasingCDF.png)



### Case 2: Decreasing function for CDF


![](Figs/DecreasingCDF.png)



### Case 3: Increasing function for PDF


![](Figs/IncreasingPDF.png)

We still look at the Example Question 1:
> [!NOTE]
> **Question**
>
>*Example Question 1:*
>	An Example is that
>	 We have a function $g(x)$
>
>	 $$Y = a X^2, (a>0, X>o)$$
>
>	 We also have a distribution of variable $X$
>
>	 $$F_X(x) = 1-\exp\lbrace-(\frac{x}{\rho})^2\rbrace$$
>
>	 We are now wondering about if we can find the expression of $F_Y(y)$
>	 And how about PDF function $f_Y(y)$

For this time, it is recommended to think about using the relationship between PDFs to obtain  $f_Y(y)$. 


*Hand Note Solution:*
![|600](Figs/Example_increasingPDF.png)





### Case 4: Decreasing function for PDF

![](Figs/DecreasingPDF.png)



> [!TIP]
> **Tip**
>
>The tip for not getting mixed in the positive and negative marks is to use an absolute form.
>
>$$f_Y(y) = f_X(g^{-1}(y))\cdot|\frac{dx}{dy}|$$
>
>We can further clarify on this. If $\frac{dx}{dy}>0$,
>
>$$f_Y(y) = f_X(g^{-1}(y))\cdot|\frac{dx}{dy}| = f_X(g^{-1}(y))\cdot \frac{dx}{dy}$$
>
>If $\frac{dx}{dy}<0$,
>
>$$f_Y(y) = f_X(g^{-1}(y))\cdot|\frac{dx}{dy}| = f_X(g^{-1}(y))\cdot (-\frac{dx}{dy})$$




### Case 5: Non one-to-one function for CDF



![](Figs/Non1to1CDF.png)



> [!IMPORTANT]
> **Summary**
>
> 1) Increasing function for CDF:
>
> $$F_Y(y) = F_X(g^{-1}(y))$$
>
> 2) Decreasing function for CDF:
>
> $$F_Y(y) = 1-F_X(g^{-1}(y))$$
>
> 3) Increasing function for PDF:
>
> $$f_Y(y) = f_X(g^{-1}(y))\cdot\frac{dx}{dy}$$
>
> 4) Decreasing function for PDF:
>
> $$f_Y(y) = f_X(g^{-1}(y))\cdot(-\frac{dx}{dy})$$
>
> 5) Non one-to-one function for CDF:
>
> $$F_Y(y) = F_X(g_2^{-1}(y)) - F_X(g_1^{-1}(y))$$
> 





---
# **3. Functions of several variables**


![](Figs/dualVarPDF.png)
### Background

For a single variable, if we have a random variable X with PDF $f_X(x)$, and we define a new random variable $Y = g(X)$, we can find the PDF of Y using the transformation formula:

$$f_Y(y) = f_X(g^{-1}(y)) \cdot \left|\frac{d}{dy}g^{-1}(y)\right|$$

where $g^{-1}$ is the inverse function of g, and the last term is the absolute value of the derivative of the inverse function.

### Multivariate Case

For functions of several variables, this concept extends to the "Jacobian transformation" or "change of variables" technique.

### The Transformation Formula

Let $\mathbf{X} = (X_1, X_2, \ldots, X_n)$ be a vector of $n$ random variables with joint PDF $f_\mathbf{X}(x_1, x_2, \ldots, x_n)$.
Let $\mathbf{Y} = (Y_1, Y_2, \ldots, Y_n)$ be a new vector of random variables defined by the transformation:

$$
\begin{align\ast}
Y_1 &= g_1(X_1, X_2, \ldots, X_n) \\
Y_2 &= g_2(X_1, X_2, \ldots, X_n) \\
&\vdots \\
Y_n &= g_n(X_1, X_2, \ldots, X_n)
\end{align\ast}
$$

The joint PDF of $\mathbf{Y}$ is given by:

$$f_\mathbf{Y}(y_1, y_2, \ldots, y_n) = f_\mathbf{X}(h_1(\mathbf{y}), h_2(\mathbf{y}), \ldots, h_n(\mathbf{y})) \cdot |J|$$

where:
- $h_1, h_2, \ldots, h_n$ are the inverse functions of $g_1, g_2, \ldots, g_n$
- $|J|$ is the absolute value of the determinant of the Jacobian matrix

### The Jacobian Matrix

The Jacobian matrix $J$ is defined as:

$$J = \left[\frac{\partial x_i}{\partial y_j}\right]$$

where $\frac{\partial x_i}{\partial y_j}$ is the partial derivative of $x_i$ with respect to $y_j$.


> [!NOTE]
> **Example**
>
>Let's consider a simple 2D example. Suppose we have random variables X and Y with joint PDF $f_{X,Y}(x,y)$, and we want to transform to polar coordinates:
>
>$$
>\begin{align\ast}
>R &= \sqrt{X^2 + Y^2} \\
>\Theta &= \arctan(Y/X)
>\end{align\ast}
>$$
>
>The Jacobian matrix would be:
>
>$$
>J = \begin{bmatrix}
>\frac{\partial x}{\partial r} & \frac{\partial x}{\partial \theta} \\
>\frac{\partial y}{\partial r} & \frac{\partial y}{\partial \theta}
>\end{bmatrix}
>= \begin{bmatrix}
>\cos(\theta) & -r\sin(\theta) \\
>\sin(\theta) & r\cos(\theta)
>\end{bmatrix}
>$$
>
>The determinant of this matrix is $r$.
>
>So, the joint PDF in polar coordinates would be:
>
>$$f_{R,\Theta}(r,\theta) = f_{X,Y}(r\cos(\theta), r\sin(\theta)) \cdot r$$



### Proof of PDF Transformation Formula (2D case)

> [!TIP]
> **Hint**
>
![](Figs/Jacobian_rectangularArea.jpg)


Let $(X, Y)$ be a pair of random variables with joint PDF $f_{X,Y}(x,y)$.
Let $(U, V)$ be a new pair of random variables defined by the transformation:

$$
\begin{align\ast}
U &= g_1(X, Y) \\
V &= g_2(X, Y)
\end{align\ast}
$$

Assume this transformation is invertible, so we can write:

$$
\begin{align\ast}
X &= h_1(U, V) \\
Y &= h_2(U, V)
\end{align\ast}
$$

Our goal is to prove:

$$f_{U,V}(u,v) = f_{X,Y}(h_1(u,v), h_2(u,v)) \cdot |J|$$

where $|J|$ is the absolute value of the Jacobian determinant.

1) First, we recall the definition of a joint cumulative distribution function (CDF):

   $$F_{X,Y}(x,y) = P(X \leq x, Y \leq y)$$

2) The probability content of a region must be preserved under the transformation. For any region $R$ in the $XY$-plane and its corresponding region $S$ in the $UV$-plane:

   $$P((X,Y) \in R) = P((U,V) \in S)$$

3) We can express this in terms of the PDFs:

$$\iint_R f_{X,Y}(x,y) \thinspace dx \thinspace dy = \iint_S f_{U,V}(u,v) \thinspace du \thinspace dv$$

4) Now, let's consider a very small rectangle in the $UV$-plane with corners at $(u,v)$, $(u+du,v)$, $(u,v+dv)$, and $(u+du,v+dv)$. The probability content of this small region is approximately:

$$f_{U,V}(u,v) \thinspace du \thinspace dv$$

5) This same probability content must be equal to the probability content of the corresponding region in the $XY$-plane. The corners of this region are:

   $(h_1(u,v), h_2(u,v))$
   $(h_1(u+du,v), h_2(u+du,v))$
   $(h_1(u,v+dv), h_2(u,v+dv))$
   $(h_1(u+du,v+dv), h_2(u+du,v+dv))$

6) The area of this region in the $XY$-plane is given by the absolute value of the Jacobian determinant:

$$
{}|J| = \left|\det\begin{pmatrix}
\frac{\partial x}{\partial u} & \frac{\partial x}{\partial v} \\
\frac{\partial y}{\partial u} & \frac{\partial y}{\partial v}
\end{pmatrix}\right| \thinspace du \thinspace dv
$$

7) The probability content of this region in the $XY$-plane is approximately:

   $$f_{X,Y}(h_1(u,v), h_2(u,v)) \cdot |J| \thinspace du \thinspace dv$$

8) Equating the probability contents from steps 4 and 7:

   $$f_{U,V}(u,v) \thinspace du \thinspace dv = f_{X,Y}(h_1(u,v), h_2(u,v)) \cdot |J| \thinspace du \thinspace dv$$

9) Cancelling $du \thinspace dv$ from both sides:

   $$f_{U,V}(u,v) = f_{X,Y}(h_1(u,v), h_2(u,v)) \cdot |J|$$

This completes the proof for the 2D case.

### Extension to "n" dimensions

The same logic extends to n dimensions. The key ideas remain:
- Probability content must be preserved under transformation.
- The Jacobian determinant represents the factor by which the transformation scales differential volume elements.

The n-dimensional version of the formula is thus a natural generalisation of the 2D case.



---
# **4. Moments of Functions of Variables**


In the Chapter of [[Random Variables]], we have introduced the moments in statistics.

> [!IMPORTANT]
> **Review**
>
> We have the $n th$ Moment:
>
> $$E[X^n] = \mu_X^{(n)} = \int_{-\infty}^{+\infty} x^n f_X(x) dx$$
>
> One example is the expected value (Expectancy) (1st order moment):
>
> $$E[X] =\mu_X = \mu_X^{(1)} =  \int_{-\infty}^{+\infty} x f_X(x) dx$$

Now we have a variable $Y$, which is expressed a s a function of another variable $X$ as $Y=g(X)$. The expected value of $Y$ is given as:

$$E[Y] = E[g(X)] = \int_{-\infty}^{+\infty}g(x)f_X(x)dx$$

The higher order moments for $Y$ are given by:

$$E[Y^n] = E[\hspace{0.28em}(g(X))^n\hspace{0.28em}] = \int_{-\infty}^{+\infty}(\thinspace g(x)\thinspace)^n\hspace{0.28em}f_X(x)dx$$

