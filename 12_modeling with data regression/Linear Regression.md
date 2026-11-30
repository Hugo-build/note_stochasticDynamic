
# Motivation

> [!NOTE]
> **Question**
>
>Why do we need regression?
>1) We need to develop relationship between dependent variables
>2)  The relationship between variables are distinct but not deterministic
>3)  We aim at the find the best relationship between variables, and make this relationship quantifiable.
>4) We can use such quantified model to predict the new output with new input values.


![](../06_Covariance%20and%20correlation/Figs/Example_linearReg.png)




*Typical type of regression models:*
- Linear regression model 
- Non-linear regression model

> [!IMPORTANT]
> **Important**
>
> The linear regression model can be used also, when the variables after transformation are found to have a semi-linear relationship.





---
# **1. Simple Linear Regression**

A simple form if a relationship between the response Y and the regressor X is the linear relationship:

$$Y = \beta_0 + \beta_1 X$$

And if we input data $\mathbf{x} = [x_1, x_2, x_3,...,x_n]^T$ (or we note $\mathbf{x}\in \mathbb{R^n}$ ), the exact output input $\mathbf{y} = [y_1, y_2, y_3,...,y_n]^T$ , we can have predicted data $\mathbf{\hat y} = [\hat y_1, \hat y_2, \hat y_3,...,\hat y_n]$ based on the input data $\mathbf{x}\in \mathbb{R^n}$ .

We can also write

$$\mathbf{\hat y} = b_0 + b_1 \mathbf{x}$$

For any $i \in \mathbb{I}$ (or $i = 1,2,3,...n$), we have 

$$\hat y_i = b_0 + b_1 x_i$$

Or we note as

$$
\left[\begin{matrix}
\hat y_1\\
\
hat y_2\\
\
hat y_3 \\
...\\
\
hat y_n
\end{matrix}\right] = b_0 + b_1 \left[\begin{matrix}
x_1\\
x_2\\
x_3 \\
...\\
x_n
\end{matrix}\right]
$$

The symbol with a hat $\hat{}$ is often used for noting that variable is a predictor. 





---
# **2. Least Square Method**

The linear model cannot go through exactly every raw data, but can get to the raw data as close as possible. Here, we introduce a term called *Residual* (error in fitting). The Residual can be expressed as the difference between the raw data and predicted value ($\mathbf{e}\in \mathbb{R^n}$).

$$\mathbf{e} = \mathbf{\hat y}-\mathbf{y}$$

And for any $i \in \mathbb{I}$ (or $i = 1,2,3,...n$), we have 

$$ e_i=  y_i- \hat y_i$$

We use $SSE$ to note the sum of squares of errors, and we prefer a linear regression with minimum $SSE$.

$$SSE = \sum_{i=1}^n e^2_i = \sum_{i=1}^n (y_i- \hat y_i)^2 = \sum_{i=1}^n (y_i- b_0 + b_1 x_i)^2$$

> [!NOTE]
> **Question**
>
>In the equation ->
>
>$$SSE = \sum_{i=1}^n e^2_i = \sum_{i=1}^n (y_i- \hat y_i)^2 = \sum_{i=1}^n (y_i- b_0 + b_1 x_i)^2$$
>
>1) Which terms are the unknown parameters? How many of them do we have ?
>2) How can we found these parameters to make the error smallest?

We have $b_0$ and $b_1$ as unknowns, and if minimum of $SSE$ is found, its partial derivative to both $b_0$ and $b_1$ should be zeros. This means that for a minimum of $SSE$, we need to solve both

$$
\begin{aligned}
\frac{\partial SSE}{\partial b_0} = 0\\
\frac{\partial SSE}{\partial b_1} = 0
\end{aligned}
$$

And we have

$$
\begin{aligned}
\frac{\partial SSE}{\partial b_0} = -2\sum_{i=1}^n (y_i- b_0 + b_1 x_i)\\
\frac{\partial SSE}{\partial b_1} = -2\sum_{i=1}^n (y_i- b_0 + b_1 x_i)x_i
\end{aligned}
$$

Then, we can solve the following equations to solve  $b_0$ and $b_1$ 

$$
\begin{aligned}
n b_0 +b_1\sum_{i=1}^n x_i =  \sum_{i=1}^n y_i\\
b_0 \sum_{i=1}^n x_i + b_1 \sum_{i=1}^n x_i^2= \sum_{i=1}^n x_i y_i
\end{aligned}
$$

We can further re-organize the equations in a linear algebra manner

$$
\left[\begin{matrix}
n & \sum_{i=1}^n x_i\\
\sum_{i=1}^n x_i & \sum_{i=1}^n x_i^2
\end{matrix}\right]
\left[\begin{matrix}
b_0\\
b_1
\end{matrix}\right] =
\left[\begin{matrix}
\sum_{i=1}^n y_i\\
\sum_{i=1}^n x_i y_i
\end{matrix}\right]
$$

And we have

$$
\left[\begin{matrix}
b_0\\
b_1
\end{matrix}\right] =
\left[\begin{matrix}
n & \sum_{i=1}^n x_i\\
\sum_{i=1}^n x_i & \sum_{i=1}^n x_i^2
\end{matrix}\right]^{-1}
\left[\begin{matrix}
\sum_{i=1}^n y_i\\
\sum_{i=1}^n x_i y_i
\end{matrix}\right]
$$



> [!TIP]
> **Hint**
>
>For an arbitrary matrix $A \in \mathbb{R}^{2x2}$ 
>
>$$
>A = \left[\begin{matrix}
>a_{11} & a_{12}\\
>a_{21}& a_{22}
>\end{matrix}\right]
>$$
>
 >We have the inverse matrix $A^{-1}$ as
>
>$$
>A^{-1} = \left[\begin{matrix}
>a_{11} & a_{12}\\
>a_{21}& a_{22}
>\end{matrix}\right]^{-1}  =  \frac{1}{a_{11}a_{22}-a_{12}a_{21}}\left[\begin{matrix}
>a_{22} & -a_{12}\\
>-a_{21}& a_{11}
>\end{matrix}\right]
>$$
>
>when $A$ is a full rank matrix, or we write the determinant of $A$

$$|A| = a_{11}a_{22}-a_{12}a_{21} \neq 0 $$



> [!NOTE]
> **Question**
>
>we have a group of data which is with respect to the tensions at a mooring rope's fairlead
>
>$$X = [1000, 500, 340, 170, 10] \hspace{0.28em}(kN)$$
>
>And we have another group of data, which is the measured offset of a floating vessel from original position.
>
>$$Y = [20, 15, 12, 7, 4] \hspace{0.28em}(m)$$
>
>Now, we desire to obtain a linear model using these data, to get an expression
>
>$$\hat Y = b_0+b_1 X$$
>
>How can we use the least square method to find the appropriate parameters $b_0$ & $b_1$ ?

*Code example:*
The function for solving the inverse of a matrix can be given as
```matlab
function invA = solve_invA(A, imethod)
% Using both given inv() function and the method in the textbook.
	switch nargin
		case 1
		    invA = inv(A);
		case 2
			switch imethod
		        case 1
	                if (A(2,2)*A(1,1)-A(1,2)*A(2,1)) == 0
	                    error("the determination of the matrix is 0 !")
	                else
	                    invA = 1/(A(2,2)*A(1,1)-A(1,2)*A(2,1))*...
			                    [A(2,2), -A(1,2);...
			                    -A(2,1), A(1,1)];
	                end
	            case 2
	                invA = inv(A);
	        end
	end

% end of function
end
```

The example solution to the question is 
```matlab
clc
clear all
close all

X = [1000, 500, 340, 170, 10];
Y = [20, 15, 12, 7, 4];

if length(X)== length(Y)
	A = [length(X) , sum(X);...
	     sum(X)    , sum(X.^2)];
else
	printf("the length of X and Y vectors are not the same, plz have a check")
end
q = [sum(Y);sum(X.*Y)];
invA = solve_invA(A, 1);
b = invA*q;

disp('========================================')
disp('A is: ------------------------------')
disp(A)
disp('q is: ------------------------------')
disp(q)
disp('b is: ------------------------------')
disp(b)
disp('========================================')
```



# **3. Data Transformations**

Transformations are used for cases where distinct linear relationships are not found. 
Some often-used transformations are listed as follows.

| Function Form <br>Relating y to x                     | Proper <br>Transformation                                                                     | Form of Simple <br>Linear Regression |
| ----------------------------------------------------- | --------------------------------------------------------------------------------------------- | ------------------------------------ |
| Exponential:<br>$$y =\beta_0 e^{\beta_1}$$            | $$\ln y = \ln \beta_0 + \beta_1 x$$<br>$$y^\ast = \ln y$$                                            | <br>Regress $y^\ast$ against $x$        |
| Power:<br>$$y = \beta_0x^{\beta_1}$$                  | $$\log y = \beta_0 + \beta_1 \log x$$<br>$$y^\ast = \log y;\hspace{0.28em}\hspace{0.28em} x^\ast =\log x$$                        | <br>Regress $y^\ast$ against $x^\ast$      |
| Reciprocal:<br>$$y = \beta_0 + \beta_1(\frac{1}{x})$$ | $$x^\ast = \frac{1}{x}$$                                                                         | <br>Regress $y$ against $x^\ast$        |
| Hyperbolic:<br>$$y = \frac{x}{\beta_0+\beta_1 x}$$    | $$\frac{1}{y} = \beta_1 + \beta_0 \frac{1}{x} $$<br>$$y^\ast = \frac{1}{y}; \hspace{0.28em}\hspace{0.28em} x^\ast = \frac{1}{x}$$ | <br>Regress $y^\ast$ against $x^\ast$      |




# **4. Multi Linear Regression**

We have

$$\mathbf{x} = [\mathbf{x_1}, \mathbf{x_2}, \mathbf{x_3},..., \mathbf{x_m}]$$

For $j = 1,2,3,...,m$, we. have $\mathbf{x_j} \in \mathbb{R}^{n\times 1}$ 

$$\mathbf{x_j} = [x_{j1}, x_{j2}, x_{j3},...,x_{jn}]^T$$

And we have $\mathbf{x} \in \mathbb{R}^{n\times m}$

$$
\mathbf{x} = \left[ \begin{matrix}
x_{11}& x_{12} & x_{13}& \dots&x_{1m}\\
x_{21}& x_{22}& x_{23}& &\\
x_{31}& x_{32}& x_{33}&&\\
\vdots&&&\ddots&\\
x_{n1}&&&&x_{nm}\end{matrix}\right]
$$

The exact output input $\mathbf{y} = [y_1, y_2, y_3,...,y_n]^T$ ,  we can have predicted data $\mathbf{\hat y} = [\hat y_1, \hat y_2, \hat y_3,...,\hat y_n]$ based on the input data $\mathbf{x}\in \mathbb{R}^{n\times m}$ . We desire to have  linear models

$$ \mathbf{\hat y} = b_0 + \mathbf{x}\cdot \mathbf{b_1} $$

This tensor operation can be expended as

$$
\left[ \begin{matrix}
\hat y_1\\
\
hat y_2\\
\hat y_3\\
\vdots  \\
\hat y_n
\end{matrix}\right] =
\left[ \begin{matrix}
x_{11}& x_{12} & x_{13}& \dots&x_{1m}\\
x_{21}& x_{22}& x_{23}& &\\
x_{31}& x_{32}& x_{33}& &\vdots\\
\vdots&&&\ddots&\\
x_{n1}&&\dots&&x_{nm}\end{matrix}\right]\cdot
\left[ \begin{matrix}
b_{11}\\
b_{12}\\
b_{13}\\
...\\
b_{1m}
\end{matrix}\right] +  b_0
$$

We define the relative error between exact outputs $\mathbf{y} = [y_1, y_2, y_3,...,y_n]^T$ and predicted outputs  $\mathbf{\hat y} = [\hat y_1, \hat y_2, \hat y_3,...,\hat y_n]$ as $\mathbf{e} \in \mathbb{R}^{n\times 1}$, and

$$
\mathbf{e} = \left[ \begin{matrix}
e_1\\
e_2\\
e_3\\
...\\
e_n
\end{matrix}\right] =
\left[ \begin{matrix}
y_1\\
y_2\\
y_3\\
...\\
y_n
\end{matrix}\right] -
\left[ \begin{matrix}
\hat y_1\\
\
hat y_2\\
\hat y_3\\
...\\
\hat y_n
\end{matrix}\right]  = \mathbf{y} - \mathbf{\hat y}
$$

Then, the sum of the square errors can be found as 

$$SSE = \mathbf{e}^T \mathbf{e} = \sum_{i=1}^{n} e_i^2 =\sum_{i=1}^{n}(y_i - \hat y_i)^2= \sum_{i=1}^{n} \left(y_i -(b_{0} + b_{11}x_{i1} + b_{12}x_{i2} + ... +b_{1m}x_{im})\right)^2$$

To minimize the $SSE$, we need to find

$$\frac{\partial\hspace{0.28em} SSE}{\partial b_{1j}} = 0, \hspace{0.28em}\hspace{0.28em}\hspace{0.28em}\hspace{0.28em}\textrm{for j = 1,2,3,...m}$$

and 

$$\frac{\partial\hspace{0.28em} SSE}{\partial b_{0}} = 0$$

And we can get a linear algebra equation as

$$
\left[ \begin{matrix}
n& \sum_{i=1}^{n}x_{1i} &\sum_{i=1}^{n}x_{1i}& \dots&\sum_{i=1}^{n}x_{1i}\\
\sum_{i=1}^{n}x_{1i}& \sum_{i=1}^{n}x_{1i}^2& \sum_{i=1}^{n}x_{1i}x_{2i}& & \sum_{i=1}^{n}x_{1i}x_{mi}\\
\sum_{i=1}^{n}x_{1i}& \sum_{i=1}^{n}x_{1i}x_{2i}& \sum_{i=1}^{n}x_{2i}^2& &\vdots\\
\vdots&&&\ddots&\\
\sum_{i=1}^{n}x_{1i}&\sum_{i=1}^{n}x_{1i}x_{mi}&\dots&&\sum_{i=1}^{n}x_{mi}^2\end{matrix}\right] \cdot
\left[ \begin{matrix}
b_0\\
b_{11}\\
b_{12}\\
b_{13}\\
\
vdots\\
b_{1m}
\end{matrix}\right] =
\left[ \begin{matrix}
\sum_{i=1}^{n}y_{i}\\
\
sum_{i=1}^{n}x_{1i}y_{i}\\
\sum_{i=1}^{n}x_{2i}y_{i}\\
\sum_{i=1}^{n}x_{3i}y_{i}\\
\
vdots\\
\sum_{i=1}^{n}x_{mi}y_{i}
\end{matrix}\right]
$$

This can be solved by 

$$
\left[ \begin{matrix}
b_0\\
b_{11}\\
b_{12}\\
b_{13}\\
\
vdots\\
b_{1m}
\end{matrix}\right] =
\left[ \begin{matrix}
n& \sum_{i=1}^{n}x_{1i} &\sum_{i=1}^{n}x_{1i}& \dots&\sum_{i=1}^{n}x_{1i}\\
\sum_{i=1}^{n}x_{1i}& \sum_{i=1}^{n}x_{1i}^2& \sum_{i=1}^{n}x_{1i}x_{2i}& & \sum_{i=1}^{n}x_{1i}x_{mi}\\
\sum_{i=1}^{n}x_{1i}& \sum_{i=1}^{n}x_{1i}x_{2i}& \sum_{i=1}^{n}x_{2i}^2& &\vdots\\
\vdots&&&\ddots&\\
\sum_{i=1}^{n}x_{1i}&\sum_{i=1}^{n}x_{1i}x_{mi}&\dots&&\sum_{i=1}^{n}x_{mi}^2\end{matrix}\right]^{-1}\cdot
\left[ \begin{matrix}
\sum_{i=1}^{n}y_{i}\\
\
sum_{i=1}^{n}x_{1i}y_{i}\\
\sum_{i=1}^{n}x_{2i}y_{i}\\
\sum_{i=1}^{n}x_{3i}y_{i}\\
\
vdots\\
\sum_{i=1}^{n}x_{mi}y_{i}
\end{matrix}\right]
$$
