
This note follows one progression:

1. Fit a linear model to data using ordinary least squares (OLS).
2. Stabilize coefficient estimates with ridge or lasso.
3. Add powers and interactions to create polynomial regression.
4. Choose distribution-matched orthogonal polynomials to obtain a polynomial chaos expansion (PCE).
5. Treat coefficients or functions probabilistically in Bayesian regression.
6. Extend Bayesian regression over functions with Gaussian processes (GPs), also called Kriging in much of the engineering and geostatistics literature.

The recurring problem is to use input-output samples to construct a model that predicts the response at new inputs. What changes from method to method is the choice of basis, the fitting objective, and how uncertainty is represented.

## 1. Regression from samples

Suppose there are $n$ observations and $p$ input variables:

$$
\mathcal D=\lbrace(\mathbf x_i,y_i)\rbrace_{i=1}^n.
$$

A regression model predicts $y$ from $\mathbf x$. A linear model in its coefficients is

$$
y_i=\beta_0+\sum_{j=1}^{p}x_{ij}\beta_j+\varepsilon_i.
$$

Here, $\beta_0$ is the intercept, $\beta_j$ is the coefficient for input $x_j$, and $\varepsilon_i$ represents unexplained error or variability.

Put the input rows into a design matrix $\mathbf X$, including a column of ones for the intercept, and the responses into $\mathbf y$. Then

$$
\mathbf y=\mathbf X\boldsymbol\beta+\boldsymbol\varepsilon.
$$

The model is “linear” because it is linear in the unknown coefficients $\boldsymbol\beta$. It does not have to be a straight line in the original inputs; transformed inputs can be columns of $\mathbf X$.

## 2. OLS, ridge, and lasso

> [!NOTE]
> **Note**
>
> OLS, ridge and lasso all work around linear regression.

### Ordinary least squares (OLS)

OLS chooses coefficients to minimize the squared difference between observed outputs and predictions:

$$
\hat{\boldsymbol\beta}_{\mathrm{OLS}}
=\arg\min_{\boldsymbol\beta}
\Vert\mathbf y-\mathbf X\boldsymbol\beta\Vert_2^2.
$$

When the columns of $\mathbf X$ are linearly independent, the solution can be written

$$
\hat{\boldsymbol\beta}_{\mathrm{OLS}}
=(\mathbf X^\mathsf T\mathbf X)^{-1}\mathbf X^\mathsf T\mathbf y.
$$

In practice, numerical algorithms solve this least-squares problem without explicitly forming the inverse. If inputs are redundant or highly correlated, the solution may be unstable or non-unique.

### Ridge regression

Ridge adds a penalty on squared coefficient size:

$$
\hat{\boldsymbol\beta}_{\mathrm{ridge}}
=\arg\min_{\boldsymbol\beta}
\left[
\Vert\mathbf y-\mathbf X\boldsymbol\beta\Vert_2^2
+\lambda\sum_{j=1}^{p}\beta_j^2
\right].
$$

The penalty discourages large coefficients and can make estimates more stable, especially when predictors are correlated. For a fixed $\lambda>0$, the solution is

$$
\hat{\boldsymbol\beta}_{\mathrm{ridge}}
=(\mathbf X^\mathsf T\mathbf X+\lambda\mathbf I)^{-1}
\mathbf X^\mathsf T\mathbf y,
$$

when the intercept is excluded from the penalty. Ridge generally shrinks coefficients toward zero but does not make them exactly zero.

### Lasso regression

Lasso uses the absolute values of the coefficients:

$$
\hat{\boldsymbol\beta}_{\mathrm{lasso}}
=\arg\min_{\boldsymbol\beta}
\left[
\Vert\mathbf y-\mathbf X\boldsymbol\beta\Vert_2^2
+\lambda\sum_{j=1}^{p}|\beta_j|
\right].
$$

This penalty can set some coefficients exactly to zero, so lasso can also select a smaller set of predictors. It is usually solved by iterative optimization rather than a single matrix formula.

For both methods, $\lambda$ controls the strength of regularization. At $\lambda=0$, the objective reduces to OLS. Larger $\lambda$ means stronger shrinkage. It is typically selected using cross-validation. Predictors should usually be standardized before penalization, since their units otherwise affect the penalty. The intercept is generally not penalized.


## 3. Polynomial regression

If a straight-line relationship is too restrictive, add powers or products of inputs as new columns in the design matrix. For one input:

$$
y=\beta_0+\beta_1x+\beta_2x^2+\cdots+\beta_qx^q+\varepsilon.
$$

For two inputs, a second-order model might include

$$
1,\quad x_1,\quad x_2,\quad x_1^2,\quad x_1x_2,\quad x_2^2.
$$

This is polynomial regression. It is nonlinear in the inputs but remains linear in the coefficients. Once the terms are chosen, OLS, ridge, or lasso can estimate their coefficients from the samples.

Polynomial degree and interaction terms determine the model’s flexibility. High degrees or many inputs can create a very large feature set and overfit, so use validation and consider regularization. Scaling or centering inputs can improve numerical conditioning.

## 4. From polynomial regression to PCE

A polynomial chaos expansion is a polynomial surrogate designed for **random inputs**. It expands the response in basis functions chosen to be orthogonal with respect to the assumed input probability distributions:

$$
Y \approx \sum_{\boldsymbol\alpha\in\mathcal A}
c_{\boldsymbol\alpha}\thinspace\Psi_{\boldsymbol\alpha}(\mathbf X).
$$

Here, $\boldsymbol\alpha$ indexes the polynomial terms, $\Psi_{\boldsymbol\alpha}$ are multivariate basis functions, and $c_{\boldsymbol\alpha}$ are coefficients fitted from simulator samples.

### Uniform inputs and Legendre polynomials

For $U\sim\mathcal U[a,b]$, map the input to $[-1,1]$:

$$
\xi=\frac{2U-(a+b)}{b-a}.
$$

Legendre polynomials are orthogonal for a uniform variable on this interval. The first few are

$$
P_0(\xi)=1,\qquad
P_1(\xi)=\xi,\qquad
P_2(\xi)=\frac{1}{2}(3\xi^2-1).
$$

“Orthogonal” means their product averages to zero for distinct terms under the input distribution:

$$
\mathbb E[P_m(\xi)P_n(\xi)]=0\quad(m\ne n).
$$

It does not mean their product is zero at every input. For multiple independent uniform inputs, multivariate terms are products of one-dimensional Legendre polynomials, for example $P_1(\xi_1)P_2(\xi_2)$.

Other input distributions call for other orthogonal polynomial families. A common pairing is Hermite polynomials for Gaussian inputs and Legendre polynomials for uniform inputs. For dependent or non-standard inputs, one may transform the inputs or construct a basis adapted to their joint distribution.


### Why use PCE?

PCE is a regression-like fit, but its basis is selected using the probability model of the inputs. With an orthonormal basis and an accurate expansion, statistics and sensitivity measures can be obtained directly from the coefficients. For example, the mean is the constant coefficient, and the variance is the sum of squares of all nonconstant coefficients.

For independent inputs, Sobol indices can also be calculated by grouping coefficients according to which inputs appear in their terms. First-order contributions use terms involving only one input; total-order contributions include all terms involving that input, including interactions. These indices describe the fitted PCE, so the surrogate must be validated. Correlated inputs require care because the usual Sobol decomposition assumes independence.

PCE coefficients can be found by projection or by regression on simulator samples. Sparse PCE may use lasso-like fitting to select a smaller set of polynomial terms. Thus PCE and polynomial regression are related: PCE uses an input-distribution-aware orthogonal polynomial basis, while ordinary polynomial regression often uses raw powers and is not automatically a probabilistic expansion.

## 5. Bayesian regression

Frequentist OLS, ridge, and lasso return coefficient estimates by optimizing an objective. Bayesian regression instead assigns a probability distribution to unknown quantities and updates it with observed data:

$$
p(\boldsymbol\beta,\sigma^2\mid\mathbf y,\mathbf X)
\propto
p(\mathbf y\mid\mathbf X,\boldsymbol\beta,\sigma^2)
p(\boldsymbol\beta,\sigma^2).
$$

The likelihood describes how the data arise for given parameters; the prior represents plausible parameter values before seeing these data; and the posterior combines both.

For the Gaussian linear model,

$$
\mathbf y\mid\boldsymbol\beta,\sigma^2
\sim\mathcal N(\mathbf X\boldsymbol\beta,\sigma^2\mathbf I),
$$

a Gaussian prior on the coefficients gives a Gaussian posterior when $\sigma^2$ is known. Instead of one coefficient vector, we obtain a distribution over plausible coefficient vectors and can average their predictions to form a posterior predictive distribution.

A zero-centered Gaussian prior on coefficients shrinks them toward zero. In the Gaussian linear model, the posterior mean corresponds to a ridge-type estimate, with the prior variance controlling the effective penalty relative to observation noise. A Laplace prior is associated with lasso-like shrinkage and sparsity; full Bayesian lasso inference also represents uncertainty in the coefficients.

Bayesian prediction distinguishes uncertainty about the latent mean response from variability in a future observation. The latter also includes observation or process noise. Bayesian intervals are conditional on the likelihood, prior, and model; they do not account for misspecification unless it is explicitly represented.

## 6. Gaussian process regression: Bayesian regression over functions

Bayesian linear regression assigns a prior to a finite set of coefficients. Gaussian process regression assigns a prior directly to an unknown function:

$$
f(\mathbf x)\sim\mathcal{GP}\big(m(\mathbf x),k(\mathbf x,\mathbf x')\big).
$$

This means that any finite collection of function values has a joint Gaussian distribution. The mean function $m(\mathbf x)$ gives the prior expected trend, and the kernel $k(\mathbf x,\mathbf x')$ specifies how strongly function values at two inputs are related. A kernel encodes assumptions such as smoothness, length scale, or periodicity.

Observed data are often modeled as

$$
y_i=f(\mathbf x_i)+\varepsilon_i,\qquad
\varepsilon_i\sim\mathcal N(0,\sigma_n^2).
$$

Let $K$ be the matrix with entries $K_{ij}=k(\mathbf x_i,\mathbf x_j)$, let $\mathbf m_X$ contain $m(\mathbf x_i)$, and let $\mathbf k_\ast$ contain $k(\mathbf x_i,\mathbf x_\ast)$ for a new input $\mathbf x_\ast$. Define $K_y=K+\sigma_n^2 I$. The posterior mean of the latent function is

$$
\mathbb E[f(\mathbf x_\ast)\mid\mathcal D]
=m(\mathbf x_\ast)+
\mathbf k_\ast^\mathsf T K_y^{-1}(\mathbf y-\mathbf m_X).
$$

The posterior variance of the latent function is

$$
\mathop{\mathrm{Var}}\nolimits[f(\mathbf x_\ast)\mid\mathcal D]
=k(\mathbf x_\ast,\mathbf x_\ast)-
\mathbf k_\ast^\mathsf T K_y^{-1}\mathbf k_\ast.
$$

A prediction interval for a future noisy observation also includes observation noise. The equations show the role of the mean function: the data update the prior trend using the residuals $\mathbf y-\mathbf m_X$, while the kernel determines how those residuals influence predictions at nearby inputs.

### Choosing a mean function

Common choices include:

- **Zero mean:** appropriate when the outputs are centered or the kernel can represent the full trend over the domain.
- **Constant mean:** allows an unknown overall output level.
- **Linear or polynomial mean:** represents a known or expected large-scale trend.
- **Physics-informed mean:** encodes a useful approximate model, with the GP learning the remaining discrepancy.

A poor mean can distort predictions, especially far from observed points where the data provide little correction. The kernel and mean function therefore express complementary assumptions: the mean gives the trend, while the GP component models departures and their correlation.

## 7. Kriging and its connection to GPs

In much of engineering, spatial statistics, and geostatistics, **Kriging and Gaussian process regression refer to closely related, often mathematically equivalent predictors**. The names reflect different traditions and parameter treatments.

A common Kriging model is

$$
Y(\mathbf x)=\mathbf h(\mathbf x)^\mathsf T\boldsymbol\beta+Z(\mathbf x),
$$

where $\mathbf h(\mathbf x)^\mathsf T\boldsymbol\beta$ is a trend or mean function and $Z(\mathbf x)$ is a zero-mean correlated random process with a covariance function. The mean function can be constant, linear, polynomial, or physically motivated. This is the trend-plus-correlated-residual view of GP regression.

Terminology often distinguishes:

- **Simple Kriging:** the mean or trend is treated as known.
- **Ordinary Kriging:** an unknown constant mean is estimated under an unbiasedness condition.
- **Universal Kriging:** the mean is an unknown linear combination of specified trend features, such as $1,x_1,x_2$.

GP regression often places priors on trend coefficients and integrates them out or estimates them; Kriging formulations often estimate trend coefficients by generalized least squares. The exact distinction depends on the formulation and software. In either case, the covariance/kernel controls correlation between residuals, and the trend controls the large-scale mean behavior.

For deterministic simulator data, zero observation noise can make Kriging interpolate the samples exactly, assuming a nonsingular covariance matrix. A small nugget or explicit noise variance is often used for numerical stability or when outputs are noisy. With noisy observations, predictions smooth rather than pass exactly through every sample.

GP/Kriging is useful when simulator evaluations are expensive and a flexible interpolator with predictive uncertainty is needed. For $n$ training samples, standard dense GP fitting typically requires cubic time in $n$ and quadratic memory, which motivates sparse or approximate methods for large datasets.

## 8. How the methods fit together

| Method | What is expanded or assigned a prior? | Main use |
|---|---|---|
| OLS / ridge / lasso | Chosen features with fitted coefficients | Regression; regularization or feature selection |
| Polynomial regression | Powers and interactions of inputs | Flexible polynomial relationship |
| PCE | Orthogonal polynomials matched to input distributions | Uncertainty propagation and variance-based GSA |
| Bayesian linear regression | Probability distribution over coefficients | Coefficient and predictive uncertainty |
| GP regression / Kriging | Probability distribution over functions, with a mean and covariance | Nonlinear interpolation with predictive uncertainty |

A practical path for an expensive engineering simulator is to begin with a simple regression baseline, add polynomial features if the response has smooth curvature, use PCE when the input distributions and output uncertainty statistics are central, and use GP/Kriging when adaptive sampling and local predictive uncertainty are useful. These methods can also be combined: for example, a GP can have a polynomial mean function, and its kernel can model the residual structure around that trend.
