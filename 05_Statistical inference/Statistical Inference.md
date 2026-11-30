

![|600](Figs/example_sample_population.jpeg)

(Source:[Why is Sampling Important? (linkedin.com)](https://www.linkedin.com/pulse/why-sampling-important-vithika-agrawal))



---
# **1. Sample and sample characteristics** 

Sampling is an important technique used in statistical field. Sampling is performed to inspect the properties of one or more physical variables. Based on the samples, we are able to describe the physical variables with reasonably selected distributions.

*Requirements*
The quality and quantity of sample data are of importance to make the statistical modeling to the real world's issues. General requirements include
- Data must represent the target condition.
- Data are statistically independent
- Sample size should be sufficiently large for robust estimation of the problem
- Uncertainties in measurement procedure should be as small as possible

*Sample characteristics*
In the previous chapter of [[Random Variables]], we have learned about stochastic variables using capital letters for notation, such as $X, Y$. And in a probability function, lowercase letters ($x, y$) are used for representing the arbitrary input values $f_X(x), f_Y(y)$. 
  When performing sampling, we need a list of samples as

  $$\lbrace x_1, x_2, x_3, ..., x_n\rbrace$$

  We have $n$ samples for a single variable $X$. Usually, we would like to have an ordered sample as

$$\lbrace x_1^\ast\leq x_2^\ast\leq x_3^\ast\leq ...\leq x_n^\ast\rbrace$$

For the sample, important statistical properties are found as
> [!CAUTION]
> **Caution**
>
>The following statistical properties are about the ==sample==. These are different from those about the ==variables==. However, later on, we would elaborate on the connections with respect to the properties of samples vs. variables. 

Mean value:

$$\bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i$$

Variance:

$$s_X^2 = \frac{1}{n-1}\sum_{i=1}^{n} (x_i - \bar{x})^2$$

Coefficient of skewness:

$$g_1 = \frac{\frac{1}{n} \sum_{i=1}^{n} (x_i-\bar{x})^3}{[\frac{1}{n-1} \sum_{i=1}^{n} (x_i-\bar{x})^2]^{3/2}}$$

Coefficient of kurtosis:

$$g_2 = \frac{\frac{1}{n} \sum_{i=1}^{n} (x_i-\bar{x})^4}{[\frac{1}{n-1} \sum_{i=1}^{n} (x_i-\bar{x})^2]^{2}}$$

Sample distribution function:

$$\hat F_X(x_k) = \frac{k}{n+1}$$

> [!NOTE]
> **Question**
>
> - The mean value we use $n$ samples, but why do we use $n-1$ in the calculation of variance?
> - The sample distribution function uses $n+1$ instead of $n$, why is that?

> [!TIP]
> **Answer**
>
>(1)
> The use of $n-1$ instead of n in calculating variance is related to the concept of degrees of freedom and sample versus population variance.
> - *Bessel's correction:* Using $n-1$ is known as Bessel's correction. It helps to correct the bias in the estimation of population variance when using a sample 
> 
> - *Degrees of freedom:* When calculating variance, we're measuring the spread of data points around the sample mean. The sample mean itself is calculated from the data, which "uses up" one degree of freedom. So, we're left with $n-1$ independent pieces of information.
> 
> - *Unbiased estimator:* Using $n-1$ makes the sample variance an unbiased estimator of the population variance. This means that, on average, it will neither overestimate nor underestimate the true population variance.
> 
> - *Small sample correction:* The difference between using $n$ and $n-1$ becomes more significant with smaller sample sizes. As the sample size increases, the difference becomes negligible.
> 
> - *Population vs. Sample:* If you know you have data for an entire population, you would use $n$. The $n-1$ correction is specifically for when you're working with a sample and trying to estimate the population variance.
> 
> (2)
> The use of $n+1$ instead of $n$ in calculating sample distribution function involves the considerations as follows 
> - *Unbiased estimation:* The primary reason for using n+1 is to create an unbiased estimator of the true cumulative distribution function. If we used n instead of n+1, the estimator would be biased, particularly for extreme values.
> - *Avoiding boundary issues:* Using n+1 ensures that the estimated probabilities never reach exactly 0 or 1. This is beneficial because in most continuous distributions, the probability of any exact value is 0, and the cumulative probability only approaches 1 asymptotically.
> - *Better representation of uncertainty:* The n+1 formulation better represents the uncertainty in the tails of the distribution. It acknowledges that there could be values beyond the observed maximum and minimum in the true population.
> - *Improved performance in small samples:* The n+1 adjustment is particularly important for small sample sizes, where the difference between n and n+1 is more pronounced.
> - *Continuity correction:* In a sense, the n+1 acts as a continuity correction, smoothing out the discrete jumps that would occur if we used n.



---
# **2. Statistical inference**

1. Selecting probabilistic model
	Theoretical reasoning  (known stochastic experiment)  
	Empirical judgement e.g. by using plotting on probability paper

2. Fitting the selected model to available data (estimation of parameters)
	Method of moments
	Method of maximum likelihood

3. Testing if fitted model is acceptable (verification) 
	Chi-square (χ^2) test
	The Kolmogorov test


---
# **3.Selecting probability model** 



> [!NOTE]
> **Example**
>
>2-parameter Weibull distribution -> probability paper
> The CDF function of a 2-parameter Weibull distribution is noted as
>
> $$F_X(x) = 1-exp\lbrace -(\frac{x}{\alpha})^\beta \rbrace \hspace{0.28em} ; x\geq 0$$
>
> We re-arrange this equation as
>
> $$exp\lbrace -(\frac{x}{\alpha})^\beta \rbrace = 1-F_X(x) $$
>
> To get a linear function, we logarithmize the equation at both sides
>
> $$(\frac{x}{\alpha})^\beta  = -ln(1-F_X(x)) $$
>
> We further logarithmize the equation
>
> $$\beta\hspace{0.28em} ln(\frac{x}{\alpha}) = ln(-ln(1-F_X(x))) $$
>
> $$\beta ln(x) - \beta ln(\alpha) = ln(-ln(1-F_X(x))) $$


> [!NOTE]
> **Question**
>
>Gumbel distribution -> probability paper
>The CDF function of a Gumbel distribution is noted as
>
>$$F_X(x) = exp\lbrace-exp\lbrace-(\frac{x-\alpha}{\beta})\rbrace\rbrace$$
>
>Can you find the probability paper of this CDF function?



---
# **4. Estimation of parameters**


### Problem definition

Assume that we have a random sample for the variable $X$ as $\lbrace x_1, x_2, ..., x_n\rbrace$.
Assume the true probability density for $X$ exists, the PDF is $f_X(x;\theta)$, and the problem is to estimate the parameter $\theta$.

The estimate of parameter $\theta$ can be noted as $\hat{\theta}$.  The notation $\hat{}$ usually refers to estimation in statistical terminologies. The estimate itself can be considered to be a random variable, noted as $\hat{\Theta}$ , when we do not have knowledge into it. It is called. the estimator. The estimator can be written as a function to our objective variable $X$.

$$\hat{\Theta} = g(X)$$

With sample data of $X$, we can estimate the parameter $\theta$. 





### Goodness criteria for estimators

1) Unbiased estimation:
		If the estimation is unbiased, ideally, we should have $E[\hat{\Theta}] = \theta$. 
		Or, in a practical manner, we have

		$$\lim_{n\rightarrow\infty} E[\hat{\Theta}] = \theta$$

2) Consistent estimation:
		We make sure that the spread around the value is small.

		$$\lim_{n\rightarrow\infty} Var[\hat{\Theta}] = \theta$$


### Estimator types

We have two types of commonly used estimators
*1.Moment estimators*

- They are easy to establish and are frequently given on closed form
- They are generally unbiased
- The asymptotic efficiency can be bad

*2.Maximum likelihood estimators:*

•They are generally unbiased
•They are often difficult to establish on closed form
•They are generally good asymptotic properties.





### Moment estimator

We have $X$ as a random variables, and we have a distribution with "m" parameters

$$f_X(x; \theta_1,\theta_2,...,\theta_m)$$

The $ith$ moment of the probability model is found as

$$\mu_X^{(i)}(\theta_1,\theta_2,...,\theta_m) = \int x^{i}f_X(x; \theta_1,\theta_2,...,\theta_m)$$

If we have a sample of $X$ as $\lbrace x_1, x_2, ..., x_n\rbrace$, we can calculate the moment for the samples

$$M_x^{(i)} = \frac{1}{n}\sum_{j=1} x_j^i$$

> [!TIP]
> **Hint**
>
>The principle behind:
>The moments of the model are assumed to be equal to the moments of the sample, if the sample is sufficient. 
>
>$$\mu_X^{(i)}(\theta_1,\theta_2,...,\theta_m) =M_x^{(i)}; \hspace{0.28em}\hspace{0.28em}(i=1,2,...,m)$$


| Variable moment                                                     | Sample moment                                                                                                 |
| ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| $$\mu_X = E[X] = \int_{-\infty}^{\infty}x f_X(x)dx$$                | $$\bar{x} = \frac{1}{n}\sum_{i=1}^{n}x_i$$                                                                    |
| $$\sigma_X^2 = Var[X] =\int_{-\infty}^{\infty}(x-\mu_X)^2f_X(x)dx$$ | $$s_X^2 = \frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar{x})^2$$                                                        |
| $$\gamma_1 = \frac{E[(X-\mu_X)^3] }{\sigma_X^3} $$                  | $$g_1 = \frac{\frac{1}{n}\sum_{i=1}^{n}(x_i-\bar{x})^3}{[\frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar{x})^2]^{3/2}}$$ |

> [!NOTE]
> **Example**
>
>We have a sampled annual maximum $Hs$ in order:
>
>$$\mathbf{x} = [9.9, 10.2, 10.5, 10.6, 11.2, 12, 12.6, 13.5, 14.6]^T$$
>
>And we use the Gumbel distribution to estimate the cumulative density function (CDF). The general form of Gumbel CDF is noted as 
>
>$$F_X(x) = \exp\lbrace -\exp\lbrace-\frac{x-\mu}{\beta} \rbrace\rbrace$$
>
>The moment for variables:
>
>$$E[X] = \alpha + 0.57722\beta$$
>
>$$STD[X] = 1.28255\beta$$



> [!NOTE]
> **Example**
>
>we use the Weibull distribution to estimate the cumulative density function (CDF). The general form of Weibull CDF is noted as
>
>$$F_X(x) = 1-exp\lbrace-(x/\alpha)^\beta\rbrace; \hspace{0.28em}\hspace{0.28em} x\geq 0$$
>
>The moment for variables :
>
>$$\mu_X = E[X] = \alpha \Gamma(1+\frac{1}{\beta})$$
>
>$$\sigma_X^2 = Var[X] = \alpha^2[\Gamma(1+\frac{2}{\beta})-\Gamma^2(1+\frac{1}{\beta})]$$





### Maximum likelihood estimator (MLE)

We have $X$ as a random variables, and we have a distribution with "m" parameters

$$f_X(x; \theta_1,\theta_2,...,\theta_m)$$

We use a vector

$$\vec{\theta} = [\theta_1,\theta_2,...,\theta_m]$$

And the probability density function can be noted as 

$$f_X(x; \vec{\theta})$$

for short.

we have a sample of $X$ as $\lbrace x_1, x_2, ..., x_n\rbrace$, we assume the observations of these samples are of independence. We can hereby define the likelihood function as

$$L(\vec \theta) = f_X(x_1;\vec{\theta}) \cdot f_X(x_2;\vec{\theta})\cdot ... \cdot f_X(x_n;\vec{\theta}) = \prod_{i=1}^{n}f_X(x_i;\vec{\theta})$$

We got a mathematical form similar to the joint distribution, but the function is a function of 
 $\vec{\Theta} = [\Theta_1,\Theta_2,...,\Theta_m]$, if we use $\Theta_j$ as the estimator for any $\theta_j, \hspace{0.28em} (j=1,2,...,m)$. 

The so-called maximum likelihood estimator is aimed at estimating the parameters $\vec{\theta} = [\theta_1,\theta_2,...,\theta_m]$ while maximizing the likelihood function $L(\theta)$. Before that, we need to clarify the basic assumptions.

> [!NOTE]
> **Assumption**
>
>$\frac{\partial L}{\partial \theta_j}$ and  $\frac{\partial^2 L}{\partial \theta_j^2}$ exits for all possible $\theta_j$
>The sample space for $X$ does not depend on the parameters $\vec{\theta}$

To maximize $L(\vec \theta)$ for any $\theta_j$, the conditions that need to be fulfilled include

$$\frac{\partial L}{\partial \theta_j}|_{\hat{\theta_j}} = 0 ;\hspace{0.28em}\hspace{0.28em} (j=1,2,...,m)$$

and

$$\frac{\partial^2 L}{\partial \theta_j^2}|_{\hat{\theta_j}}<0 ;\hspace{0.28em}\hspace{0.28em} (j=1,2,...,m)$$

This means that at the estimate of $\theta$, noted as $\hat{\theta}$ , if we find the first order partial derivative of $L$ to be zero, and second order partial derivative is negative, ideally, we are finding the maximum of the likelihood function $L$. 

> [!CAUTION]
> **Caution**
>
>When we are searching for the maximum, we aim at finding the global maximum instead of the local maximum. 

> [!TIP]
> **Hint**
>
>Quite often, it is convenient to work with natural logarithm  of $L(\vec \theta)$, we note
>
>$$l(\theta) = \ln L(\theta)$$
>
>in order to find the maximum likelihood.
>
>Since the natural logarithm function is strictly monotone function, if $l(\theta)$ finds its maximum at certain estimate $\vec{\hat\theta}$, $L(\theta)$ will also find its maximum at the same estimate. 
>
>The benefit of taking the natural logarithm of $L(\theta)$ is that the production will be transformed to summation. It will be convenient for taking partial derivative  to the function.
>
>$$l(\theta) =  \ln L(\theta) = \prod_{i=1}^{n}f_X(x_i;\vec{\theta}) = \sum_{i=1}^{n}\ln[f_X(x_i;\vec{\theta})]$$
>
>The 1st order partial derivative at  any $\theta_j$,
>
>$$\frac{\partial l}{\partial \theta_j} = \sum_{i=1}^{n} \frac{\partial}{\partial \theta_j}\ln[f_X(x_i;\vec{\theta})] ;\hspace{0.28em}\hspace{0.28em} (j=1,2,...,m)$$
>
>The 2nd order partial derivative ,
>
>$$\frac{\partial^2 l}{\partial \theta_j^2} = \sum_{i=1}^{n} \frac{\partial^2}{\partial \theta_j^2}\ln[f_X(x_i;\vec{\theta})] ;\hspace{0.28em}\hspace{0.28em} (j=1,2,...,m)$$


---
# **7. Statistical tests**

 Both **Chi-Square test** and **Kolmogorov-Smirnov (K-S) test** are methods for evaluating the fitness of probability of the probability model with the sample data.

| **Feature**        | **Chi-Square Test**               | **Kolmogorov-Smirnov Test**                |
| ------------------ | --------------------------------- | ------------------------------------------ |
| **Purpose**        | Goodness-of-fit or independence   | Goodness-of-fit or distribution comparison |
| **Data type**      | Categorical / discrete            | Continuous (or ordinal)                    |
| **Test statistic** | $\chi^2 = \sum \frac{(O-E)^2}{E}$ | $D = \sup_x \Vert F_{n1}(x) - F_{n2}(x)\Vert$     |
| **Assumptions**    | Expected frequencies ≥ 5          | Distribution-free, continuous data         |
| **Output**         | p-value from χ² distribution      | p-value from K-S table                     |
| **Sensitivity**    | Less sensitive in small samples   | More sensitive to shape differences        |
| **Use case**       | When data are grouped into bins   | When testing raw ordered data              |


> [!NOTE]
> **Question**
>
>Some statistical counts are performed to get the counts of values between an interval. For example, below -2.50, there is only 1 case; between -2.50 and -2.00, there is 0 cases and etc..
>The data is assumed to follow a Gaussian distribution/Normal distribution, and how would u justify this in both Chi square test?
>
>| Bin Edges | Counts |
| --------- | ------ |
| -2.50     | 1      |
| -2.25     | 0      |
| -2.00     | 4      |
| -1.75     | 3      |
| -1.50     | 10     |
| -1.25     | 13     |
| -1.00     | 17     |
| -0.75     | 15     |
| -0.50     | 24     |
| -0.25     | 15     |
| 0.00      | 30     |
| 0.25      | 21     |
| 0.50      | 18     |
| 0.75      | 9      |
| 1.00      | 4      |
| 1.25      | 9      |
| 1.50      | 4      |
| 1.75      | 0      |
| 2.00      | 1      |
| 2.25      | 2      |


> [!TIP]
> **Solution**
>
> The frequencies of each interval can be plotted in a histogram as the columns in the figure.
>  For a Gaussian distribution, we can infer the parameters through moment estimation.
>  
>  $$\mu = \bar{x} = \sum_i^n\frac{1}{2}(x_{i-1} +x_i) \frac{f_i}{\sum_i^n f_i}\Delta x = -0.04$$
>
>  $$\sigma = s_X = \sum_i^n (\frac{1}{2}(x_{i-1} +x_i)-\bar{x})^2 \frac{f_i}{\sum_i^n f_i}\Delta x = 0.93$$
>
>  ![|600](Figs/hitsogram.png)
> The data is estimated to follow a Gaussian distribution $g_E(x)\sim\mathbf{N}(-0.04, 0.93)$
> For the Chi-square test, we let each $O$ be the frequency we have from raw data, each $f_i$. And we have estimated frequencies as $E_i = \sum_i^n f_i\cdot g_E(\frac{1}{2}(x_{i-1} +x_i))$
>
> $$\chi_{obs}^2 = \sum_{i=1}^{n} \frac{(O_i-E_i)^2}{E_i} = 23.8$$
>
> For $\chi$ distribution, the PDF can be developed by
>
> $$f(x; k) = \frac{1}{2^{k/2} \Gamma(k/2)} x^{k/2 - 1} e^{-x/2}$$
>
> For finding the probability of rejecting, we need to find 
>
> $$p(\chi>=\chi_{obs}) = 1 - F(\chi_{\text{obs}}; k) = 0.20$$
>
> Since the probability of rejecting is only 0.2, it can be roughly said the fitting of the Normal distribution is acceptable.

In the above questions, the interval and counts are established from randomly generated data. A workflow for this can be found in the following code example. 

```matlab
% Normal distribution test
clear; clc; close all;
savingDir = 'simpleNorm/';

% Set random seed for reproducibility
rng(420);

% Generate sample data
n = 200;
data = randn(n, 1); % Standard normal distribution (mean=0, std=1)

% Save sample data
writematrix(data, [savingDir 'sample_data.csv'], 'Delimiter', ',');

% Create figure for histogram
figure('Position', [100 100 800 500]);
nbins = 20;

% Create histogram and get bin information
[counts, edges] = histcounts(data, nbins);
centers = (edges(1:end-1) + edges(2:end))/2;

% Plot histogram
histogram(data, nbins, 'EdgeColor', 'black', 'FaceAlpha', 0.7);
hold on;

% Plot normal distribution curve
x = linspace(min(data), max(data), 200);
mu = mean(data);
sigma = std(data);
y = normpdf(x, mu, sigma) * length(data) * (max(data)-min(data))/nbins;
plot(x, y, 'r-', 'LineWidth', 2);

% Add labels and title
title('Histogram of Sample Data');
xlabel('Value');
ylabel('Frequency');

grid on;

% Save histogram data
histData = [edges(1:end-1)', counts'];
writematrix([["Bin Edges", "Counts"]; num2cell(histData)], ...
[savingDir 'histogram_data.csv']);
```




---
# **6. Confidence interval**


> [!NOTE]
> **Problem**
>
>Assume that we have a random sample for the variable $X$ as $\lbrace x_1, x_2, ..., x_n\rbrace$. We use an estimator $\hat\Theta$ to find out suitable estimate $\hat\theta$ of the parameters that exist in the PDF function for variable $X$. 
>
>However, even the most efficient unbiased estimator is unlikely to estimate the population parameter exactly. 


> [!TIP]
> **Hint**
>
>If is recommended to determine an interval within which we can expect to find the value of the parameter. Such an interval is called an interval estimate.
>
>A confidence interval is an interval $[\hat\theta_L, \hat\theta_U]$, within which high probability will come to contain the value of the unknown parameter $\theta$.
>


The confidence interval $[\hat\theta_L, \hat\theta_U]$ is a so-called $(1-\alpha)100$% confidence interval for $\theta$ if:

$$P(\hat\Theta_L<\theta< \hat\Theta_U) = 1-\alpha$$

Here, $\alpha \in (0,1)$, and we have a probability of $1-\alpha$ of selecting a random sample that will produce an interval containing $\theta$. 

> [!TIP]
> **Hint**
>
>$1-\alpha$ is the confidence coefficient or the degree of confidence; $\hat{\theta_L}$ and $\hat{\theta_U}$ are the lower and upper confidence limits. 


As we mentioned, the confidence interval $[\hat\theta_L, \hat\theta_U]$ is a  $(1-\alpha)100$% confidence interval for $\theta$, the confidence level looks like:
![](Figs/confInterval.png)

If we have $90$% confidence for $\theta$, $\alpha = 10$%, and we found at the two ends we have $5$% confidence for $\theta$ gets out of $[\hat\theta_L, \hat\theta_U]$. 


> [!IMPORTANT]
> **Important**
>
>There are often cases that it is difficult to compute a confidence intervals from theory.
  An alternative method is to use resampling technique (Monte Carlo Simulations) to find the confidence intervals (bootstrap confidence intervals).
  Such method allows to set confidence intervals without having to make unreasonable assumptions. This will be introduced in the [[Monte Carlo Simulations]] lecture.





