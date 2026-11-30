
### Rosenblatt Transformation and Environmental Contours

The Rosenblatt transformation is a method used in probability theory and statistics to transform a set of dependent random variables into a set of independent uniform random variables. In the context of environmental contours, it's particularly useful for dealing with multivariate probability distributions.

The Rosenblatt transformation can be expressed mathematically as follows:

$$U_1 = F_1(X_1)$$

$$U_2 = F_{2|1}(X_2|X_1)$$

$$U_3 = F_{3|1,2}(X_3|X_1,X_2)$$

$$\vdots$$

$$U_n = F_{n|1,2,\ldots,n-1}(X_n|X_1,X_2,\ldots,X_{n-1})$$

Where:
- $X_i$ are the original random variables
- $U_i$ are the transformed uniform random variables
- $F_1$ is the cumulative distribution function (CDF) of $X_1$
- $F_{i|1,2,\ldots,i-1}$ is the conditional CDF of $X_i$ given $X_1,X_2,\ldots,X_{i-1}$

In the context of environmental contours, the Rosenblatt transformation is useful because it allows us to:

1. Transform dependent environmental variables into independent uniform variables.
2. Generate contours in the uniform space.
3. Transform these contours back to the original space of environmental variables.

The inverse transformation is given by:

$$X_1 = F_1^{-1}(U_1)$$

$$X_2 = F_{2|1}^{-1}(U_2|X_1)$$

$$X_3 = F_{3|1,2}^{-1}(U_3|X_1,X_2)$$

$$\vdots$$

$$X_n = F_{n|1,2,\ldots,n-1}^{-1}(U_n|X_1,X_2,\ldots,X_{n-1})$$

This allows us to map points from the uniform space back to the original environmental variable space, which is crucial for interpreting the results in practical applications.


 With a specific marginal distribution for significant wave height (Hs) and a conditional distribution for wave period given wave height (Tp|Hs), we can walk through the process of applying the Rosenblatt transformation to create an environmental contour.

We break down the process:

1. Define the marginal distribution of Hs
2. Define the conditional distribution of Tp given Hs
3. Apply the Rosenblatt transformation
4. Create a circle in the standard normal space
5. Transform the circle back to the original space







6. Marginal distribution of Hs:
You've provided a piecewise distribution for Hs, which is lognormal for Hs ≤ 5m and Weibull for Hs > 5m .

7. Conditional distribution of Tp given Hs:
 a lognormal distribution for Tp given Hs.

8. Rosenblatt transformation:
The Rosenblatt transformation for this bivariate case would be:

$$U_1 = \Phi^{-1}(F_{Hs}(h))$$

$$U_2 = \Phi^{-1}(F_{Tp|Hs}(t|h))$$

Where $\Phi^{-1}$ is the inverse standard normal CDF, $F_{Hs}$ is the CDF of Hs, and $F_{Tp|Hs}$ is the conditional CDF of Tp given Hs.




