
Good tutorial to the Fundamentals can also be found in [Random variables (video) | Khan Academy](https://www.khanacademy.org/math/statistics-probability/random-variables-stats-library/random-variables-discrete/v/random-variables) , [Random Variable: Definition, Types, How Its Used, and Example (investopedia.com)](https://www.investopedia.com/terms/r/random-variable.asp)
![|400](Figs/dices_BlackAndWhite.png)

---
# **1. Random variables and uncertainties**

### Deterministic and Random Variables

We have two types of variables in general, 
* Deterministic variables
* Random (stochastic) variables

#deterministic
The deterministic one often refers to a fixed value, such as 
- the acceleration of gravity $g$ at a given location, 
- the water density $\rho$ under certain temperature and pressure,
- the $\pi$ value
It is a constant under certain circumstances, when we can assume it not changing with time and space domain.


#Stochastic
Such variable is with non-negligible uncertainties at a given circumstance. It may change against either time or space. For example, 

- The rainfall is an important variable when we decide on what to wear and where to go on weekends.
	![|300](Figs/A_vivid_image_where_there_is_heavy_rain_and_wind_blowing_the_umbrella_of_people.png)


- We concern about the wind load to a building, bridge or an offshore platform. The wind speed has its variety.  We need to consider such variety in the design and measurement.

	![|300](Figs/Strong_storm_over_an_oil_and_gas_platform.png)


> [!WARNING]
> **Attention**
>
>- a deterministic quantity can be random when we lack of knowledge or we do not limit the scope.
>- We can change some random variables to deterministic ones, if we can assure that value is constant at certain circumstance. 



### Classification of Uncertainties

*Inherent randomness* #Inherent_randomness
This is also called <span style="color:rgb(192, 0, 0)">aleatory uncertainty</span>. It is associated with the inherent random nature. It refers to events that are changing all the time, such as the weather. We cannot find very clear pattern from everyday's weather. It is the same for the sea state. The storm at the ocean is quite <span style="color:rgb(0, 176, 80)">random</span>. 

![|600](Figs/example_extremeWave.gif)


*Epistemic randomness* #Epistemic_randomness
This type of uncertainty is relevant to our <span style="color:rgb(192, 0, 0)">measurement</span> and <span style="color:rgb(192, 0, 0)">understanding</span> of an event. This kind of uncertainty is eliminated by extending measurement (<ins>collecting more data</ins>) and learning the pattern. 

An example of the noise from the measurement using sensors is give as follows. The varying curve denotes the signal with sensor noise. In our real world measurements, such noises can be reduced but cannot be fully eliminated. 

![|500](Figs/sensor_noise.png)
(Source: [2. Noise Processes and Measurement Sensitivity - Open Quantum Sensing and Measurement Notes (tudelft.nl)](https://qsm.quantumtinkerer.tudelft.nl/2_noise_types/))


> [!WARNING]
> **Attention**
>
>These two types of uncertainty usually comes together. We observe the natural events with their inherent uncertainties, and those epistemic uncertainty comes along with our observations. Our observations may be biased with limited observation time and accuracy. 



### Random variables

We have both *discrete variables* and *continuous variables* used in describing a stochastic process. 

![](Figs/Example_variable.png)

The number of red balls is a discretized value, and the waiting time for getting served is a continuous variable. 

> [!WARNING]
> **Attention**
>
> In our applications of offshore system design, most of variables used are in a continuous form. We describe the wave, wind, ocean current and etc. using continuous form. 
However, in the measurement, what we obtained are discretized data. The data is processed/fitted to get a continuous distribution.

The distribution of a discretized variable looks like
![](Figs/example_discretize_form.png)

And the distribution of a continuous variable looks like
![](Figs/example_continous_form.png)


> [!NOTE]
> **Question**
>
>what is the benefit of a continuous form?


### Notations for random variables

We use *Italian capital letters* for random variables

$$X$$

we use *lower case letters* for values within functions

$$ x $$

A cumulative probability function is written as

$$F_X(x) = P[X\leq x]$$

We also use *lower case letters with arrow* for describing possible outcomes of a random variable --> samples

$$\vec x = [x_1, x_2, x_3, ... , x_n]^T$$

This is a notation for vectors, or using bold font:

$$\mathbf x = [x_1, x_2, x_3, ... , x_n]^T$$





---
# **2. Description of random variables**


**Frequency & Probability**

Frequency is the measured number of the target events out of all the measurements.

$$freq(X=x) = \frac{n_x}{N}$$

When our measurement is sufficient, the frequency of an event tends to converge to a value, that is so-called probability. For a discretized variable $X$,

$$\lim_{N\rightarrow\infty} \frac{n_x}{N} = P[X=x]$$

and for a continuous variable  $X$,

$$\lim_{N\rightarrow\infty} \frac{n_x}{N} = P[x<X\leq x+\Delta x], \hspace{0.28em} \Delta x\rightarrow 0$$

Therefore, the probability of an event is the expected frequency of an event that is realized. And the probability is represented as a function. We usually use:
- probability mass function
- Probability density function (PDF)
- Cumulative distribution function (CDF)



**probability mass function (PDF and CDF for discretized variables)**

When we got a sufficient measurement for variable $Y$
The probability density can be be expressed as

$$ f_Y(y_i) = P[Y=y_i] \approx freq(Y=y_i)\hspace{0.28em},(i=1,2,3,...,n)$$

$$0\leq f_Y(y_i)\leq1$$

$$\sum f_Y(y_i)=1$$

The cumulative probability is 

$$F_Y(y_n) =  P[Y\leq y_n] = \sum_{i=1}^n f_Y(y_i) \Delta y \approx \sum_{i=1}^n freq(Y=y_i)\Delta y$$

when $\Delta y$ is sufficiently small.



**Probability density function (PDF)** 

We use lower case notation to represent the PDF function.


$$f_X(x)dx = P[x<X\leq x+dx] = F_X(x+dx)-F_X(x) $$

$$f_Y(y)dy = P[y<Y\leq x+dy] = F_X(y+dy)-F_X(y) $$



**Cumulative distribution function (CDF)**

We use capital letter represent the CDF function as

$$F_X(x) = \int_{-\infty}^x f_X(x)\hspace{0.28em}dx = P[X<=x]$$

$$F_Y(y) = \int_{-\infty}^y f_Y(y)\hspace{0.28em}dy = P[Y<=y]$$




---
# **3. Characteristics of random variables**

"Moments" is a statistical terminology. The moments of a function are quantitive measures related to the shape of the function's graph. In other words, we need "moments" to describe the functions related to our random variables. The moments are related to some terms that we are familiar with (e.g. Expectancy, Standard deviation). 


**The Moments:**

$n th$ Moment:

$$\mu_X^{(n)} = \int_{-\infty}^{+\infty} x^n f_X(x) dx$$

(i) ==Expected value (Expectancy) (1st order moment)==:

$$\mu_X = \mu_X^{(1)} = E[X] = \int_{-\infty}^{+\infty} x f_X(x) dx$$

Central moment:

$$\bar\mu_X^{(n)} = \int_{-\infty}^{+\infty} (x-\mu_X)^n f_X(x) dx$$

$$\bar\mu_X = \bar\mu_X^{(1)} = \int_{-\infty}^{+\infty} (x-\mu_X) f_X(x) dx = \int_{-\infty}^{+\infty} x f_X(x) dx -\int_{-\infty}^{+\infty}  \mu_X f_X(x) dx = \mu_X - \mu_X = 0$$

(ii) ==Variance (2nd order central moment)==:

$$Var[X] = \sigma_X^2 = \bar\mu_X^{(2)} = \int_{-\infty}^{+\infty} (x-\mu_X)^2 f_X(x) dx = E[X^2]-\mu^2_X$$

==Standard deviation==:

$$\sigma_X = \sqrt{Var[X]}$$

Coefficient of variation (**CoV**): 

$$\delta_X = \frac{\sigma_X}{\mu_X }$$



(iii) Skewness (3rd central moment):
![|300](Figs/Example_skewness.png)

$$E[(X-\mu_X)^3] = \int_{-\infty}^{+\infty}(x-\mu_X)^3 f_X(x) dx$$

Coefficient of skewness:

$$\gamma_1 = \frac{E[(X-\mu_X)^3] }{\sigma_X^3} $$



(iv) Kurtosis (4th central moment):
![|160](Figs/Example_kurtosis.png)

$$E[(X-\mu_X)^4] = \int_{-\infty}^{+\infty}(x-\mu_X)^4 f_X(x) dx$$

Coefficient of kurtosis:

$$\gamma_2 = \frac{E[(X-\mu_X)^4] }{\sigma_X^4} $$

**Applications:**

The modern applications often involve:
- uncertainty quantification in terms of environmental conditions, environmental loads,
- integration with machine learning algorithms,
- uncertainty quantification in terms of extreme structural responses or fatigue.




---
# **4. Joint probability distribution**

![|230](Figs/a_statistician.png)

This section explores on fundamentals on [[#Joint distribution of two variables]], on [[#Marginal distribution]], [[#Conditional distribution]] as well as [[#Two independent distribution]]. 

The principal application of these knowledge is about developing environmental scatter diagrams used for experiment or simulation assisted designs. 

For a floating offshore wind turbine,
![|300](Figs/rigid_floater.png)


Example of fatigue design check workflow:

![|650](Figs/code_flow_ri.png)
(source: [NTNU Open: Novel Modeling and Fatigue Analysis for Early-phase Design of a 15-MW FOWT](https://ntnuopen.ntnu.no/ntnu-xmlui/handle/11250/3016401))

The highlighted block in the figure is what we do in this lecture, we estimate on a sea state probabilistic model and produce the scatter diagram to instruct our design checks. 

An example of the scatter diagram:
![|650](Figs/SD_Uw12.png)
The highlighted values in this diagram is the probability that corresponding sea state occurs in long term. ($Hs$ denotes "<span style="color:rgb(0, 176, 80)">Significant Wave Hight</span>", and $Tp$ denotes "<span style="color:rgb(0, 176, 80)">peak wave period</span>" ).

A reference study is found-able as in <span style="color:rgb(0, 176, 240)">Li et al. (2013)</span>

> [!NOTE]
> **Cite**
>
>Ma, Yu. "Novel modeling and fatigue analysis for early-phase design of a 15-mw fowt." Master's thesis, NTNU, 2022.
>
>Li, L, Gao, Z, & Moan, T. "Joint Environmental Data at Five European Offshore Sites for Design of Combined Wind and Wave Energy Devices." _Proceedings of the ASME 2013 32nd International Conference on Ocean, Offshore and Arctic Engineering_. _Volume 8: Ocean Renewable Energy_. Nantes, France. June 9–14, 2013. V008T09A006. ASME. [https://doi.org/10.1115/OMAE2013-10156](https://doi.org/10.1115/OMAE2013-10156)


### Joint distribution of two variables
![|500](Figs/example_jointProb.png)

A joint distribution describes the simultaneous behaviour of two or more random variables. It specifies the probability distribution for multiple random variables considered together.

The joint probability density function for two variables can be expressed as

$$f_{XY}(x,y) = P[(x < X\leq x+dx)\cap(y<Y\leq y+dy)]$$

The joint cumulative distribution function for two variables is defined as

$$F_{XY}(x,y) = P[(X\leq x)\cap(Y\leq y)]$$

The PDF can be obtained by differentiating in both $x$ and $y$

$$f_{XY}(x,y) = \frac{\partial^2 F_{XY}(x,y)}{\partial x \partial y}$$

If we need to obtain the CDF from PDF, we can integrate over $x$ and $y$

$$F_{XY}(x,y) = \int_{-\infty}^{y}\int_{-\infty}^{x} f_{XY}(u,v)\thinspace du\thinspace dv$$

The <span style="color:rgb(0, 176, 80)">joint distribution</span> functions have the following properties:

a) The all-dimension negative infinity of the joint CDF tends to be zero; The positive infinity tends to be one.

$$F_{XY}(-\infty, -\infty) = 0$$

$$F_{XY}(+\infty, +\infty) = 1$$

b)  When at any negative infinity, the joint CDF tends to be zero; When all dimensions except one are at positive infinity, the joint CDF converges to the marginal CDF of that exception. 

$$F_{XY}(-\infty, y) = 0, \hspace{0.28em}\hspace{0.28em}\text{for any y}$$

$$F_{XY}(+\infty, y) = F_Y(y)$$

$$F_{XY}(-\infty, x) = 0, \hspace{0.28em}\hspace{0.28em}\text{for any x}$$

$$F_{XY}(+\infty, x) = F_X(x)$$

c) Joint CDF is positive and homogeneously increasing over each dimension.

$$F_{XY}(x,y) \geq 0$$

when $\Delta x$  and $\Delta y$,

$$F_{XY}(x+\Delta x,y+\Delta y) \geq F_{XY}(x,y) $$

d) Joint PDF is also positive, and the integration over all dimensions is one.

$$f_{XY}(x,y) \geq 0$$

$$\int_{-\infty}^{+\infty}\int_{-\infty}^{+\infty}f_{XY}(x,y)dx dy = 1$$



### Marginal distribution

The marginal PDF and CDF functions are used to describe the distribution of single variables. The relationships with joint PDF and CDF are given as follows. 

*Marginal PDF*

$$f_X(x) = \int_{-\infty}^{+\infty}f_{XY}(x,y)dy$$

$$f_Y(y) = \int_{-\infty}^{+\infty}f_{XY}(x,y)dx$$

*Marginal CDF*

$$F_X(x) = \int_{-\infty}^{x}\int_{-\infty}^{+\infty} f_{XY}(x,y)dydx$$

$$F_Y(y) = \int_{-\infty}^{+\infty}\int_{-\infty}^{y} f_{XY}(x,y)dydx$$




### Conditional distribution

Conditional distribution is a fundamental concept in probability theory and statistics, with wide-ranging applications in modern data analysis and modeling.

A conditional distribution describes the probability distribution of a random variable, given that another random variable (or several variables) takes on a specific value. It's denoted as  $f_{Y|X}(y,x)$, read as "the probability density of Y given X."

$$f_{X|Y}(x|y) = \frac{f_{XY}(x,y)}{f_Y(y)}$$

$$f_{Y|X}(y|x) = \frac{f_{XY}(x,y)}{f_X(x)}$$

$$f_{XY}(x|y) = f_{Y|X}(y|x) f_X(x) = f_{X|Y}(x|y) f_Y(y)$$



### Two independent distribution

Statistical independence is often pre-assumed to simplify our questions. When variables, processes (or intervals of a realization) are regarded as independent from each other, we have the conditional distribution collapses to a marginal distribution.

$$f_{XY}(x,y) = f_X(x) \hspace{0.28em} f_Y(y)$$

$$f_{X|Y}(x|y) = f_X(x)$$

$$f_{Y|X}(y|x) = f_Y(y)$$


> [!NOTE]
> **Example**
>
>**Joint, marginal & conditional distributions used in offshore wind turbine design**
>
>The given probability model describing the joint distribution of $H_s, T_p$ and $U_w$  can be written as
>
>$$f_{U_w,H_s,T_p}(u,h,t) = f_{U_w}(u)  \cdot f_{\left.H_s\right|U_w}(\left.h\right|u)  \cdot f_{\left.T_p\right|H_s}(\left.t\right|h) $$
>
>This probability model is a simplified model, the conditional distribution of $T_p$ with given $U_w$ and $H_s$ is replaced by the conditional distribution of $T_p$ with given $H_s$. The marginal distribution of mean wind speed $U_w$ follows the two-parameter Weibull distribution.

$$f_{U_w}(u) = \frac{\alpha_u}{\beta_u}(\frac{u}{\beta_u})^{\alpha_u - 1} \cdot exp[-(\frac{u}{\beta_u})^{\alpha_u}]$$

The $\alpha_u$ and $\beta_u$ are shape and scale parameters respectively, $\alpha_u = 2.209$ and $\beta_u = 9.409$. The conditional PDF of $H_s$ over $U_w$ is given as a two-parameter Weibull distribution.

$$f_{\left.H_s\right|U_w}(\left.h\right|u) = \frac{\alpha_{HC}}{\beta_{HC}}(\frac{h}{\beta_{HC}})^{\alpha_{HC} - 1} \cdot exp[-(\frac{h}{\beta_{HC}})^{\alpha_{HC}}]$$

Here, the $\alpha_{HC}$ and $\beta_{HC}$ are shape and scale parameters respectively, expressed by the form of power functions of mean wind speed.
The $a_1, a_2, a_3, b_1, b_2$ and $b_3$ are the parameters obtained by fitting the raw hindcast data.

$$
\begin{aligned}
\alpha_{HC} = a_1 + a_2 \cdot u^{a_3}\\
\beta_{HC}= b_1 + b_2 \cdot u^{b_3}
\end{aligned}
$$

For conditional distribution of Tp given Hs, the data  follow as lognormal distribution.

$$f_{\left.T_p\right|H_s}(\left.t\right|h) = \frac{1}{\sqrt{2\pi}\sigma_{LCT}t} \cdot exp[-\frac{1}{2}(\frac{ln(t)-\mu_{LCT}}{\sigma_{LCT}})^2]$$

$\mu_{LCT}$ and $\sigma_{LCT}$ are the mean value and the standard deviation of $ln(t)$. Here, the $\mu_{LCT}$ and $\sigma_{LCT}$ are written as the functions of $H_s$, while the $c_1, c_2, c_3, d_1, d_2$ and $d_3$ are the parameters obtained by smoothing the $H_s$.

$$
\begin{split}
\mu_{LTC} = c_1 + c_2 \cdot h^{c_3}\\
\sigma_{LTC}^2 = d_1 + d_2 \cdot exp(d_3 h)
\end{split}
$$

With the joint distribution of environmental condition, the next step is to define the working conditions as the input of time domain simulations


The slices from the joint distribution can be found as follows.
![](Figs/example_JointDistribution.png)




