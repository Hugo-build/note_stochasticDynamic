
# **Using short-term analysis for long-term prediction**

### <span style="color:rgb(255, 192, 0)">Short term and long term conditions</span>
We take the wave conditions as the example.
Short-Term and Long-term Conditions are classified as 

**Short-term:**
- Stationary: 1h - 3h (linear waves, Gaussian);
- Stochastic process, spectral density function (wave spectra);
- Characterized by significant wave height (Hs), spectral peak period (Tp), propagation direction and other spectral parameters.

**Long-term:**
- Joint distribution in design life time, 50 years;
- Directional distribution.


### <span style="color:rgb(255, 192, 0)">Estimation of Long-Term Extremes</span>
Rules for design of offshore structures require that response values to be used as characteristic values for design shall correspond to specified annual exceeding probabilities, noted as $q$

$$\text{Annual exceeding probabilities for ULS design check}:q = 10^{-2}$$

$$\text{Annual exceeding probabilities for ALS design check}:q=10^{-4}$$

In order to deliver proper estimates for these quantities, we have to add up exceeding probabilities from all possible sea states. We need to establish the *long-term distribution of the responses*. 

> [!IMPORTANT]
> **Important**
>
>Exceedance probability: the probability that a certain value will be exceeded;
>
>Return period: also known as a recurrence interval, is an average time between events to occur.

Practical methods for extreme load effects include but does not limit to
- The design wave approach
- The design sea state approach
- **The full long-term approach** (Most accurate approach)
- *Environmental contour approach* (Efficient approach in engineering practices)
- Adaptive learning approach 



### <span style="color:rgb(255, 192, 0)">Full Long-term Response Analysis</span>
Denote the wave load effect as $X(t)$. We assume the wave sequences of **3-hour stationary** conditions, expressed with environmental conditions $Hs$ and $Tp$. 

> [!NOTE]
> **Question**
>
>How shall we establish long-term distributions of the responses? (We have to add up exceedance probabilities from all possible sea state)

The environmental distribution can be established with a scatter diagram using hindcast data.
 
Example scatter diagram:
![](Figs/ScatterDiagram.png)

The **long-term distribution of the 3-hour maximum** responses for all sea states is given as:

$$F_{X\hspace{0.28em}3hr\hspace{0.28em}max} = \int_h \int_t F_{X\hspace{0.28em}3hr\hspace{0.28em}max|Hs,Tp}(x|h,t) \hspace{0.28em}f_{Hs,Tp}(h,t) \hspace{0.28em}dtdh$$

In this equation,

$$F_{X\hspace{0.28em}3hr\hspace{0.28em}max|Hs,Tp}(x|h,t) \hspace{0.28em}\hspace{0.28em}\hspace{0.28em} \text{}$$

is the short-term distribution of the 3-hour maximum for a given sea state.

$$f_{Hs,Tp}(h,t) \hspace{0.28em}\hspace{0.28em}\hspace{0.28em}\text{}$$

is the long-term distribution of the sea state parameters, Hs and Tp.

### Estimation of Long-term extremes
Since **long-term distribution of the 3-hour maximum** responses for all sea states is given as:

$$F_{X\hspace{0.28em}3hr\hspace{0.28em}max, Hs, Tp}(x,h,t) = F_{X\hspace{0.28em}3hr\hspace{0.28em}max}(x(h,t)) = \int_h \int_t F_{X\hspace{0.28em}3hr\hspace{0.28em}max|Hs,Tp}(x|h,t) \hspace{0.28em}f_{Hs,Tp}(h,t) \hspace{0.28em}dtdh$$

The long-term extremes can be found by solving

$$1-F_{X\hspace{0.28em}3hr\hspace{0.28em}max}(\hat x_q(h,t)) = \frac{q}{2920}$$

> [!IMPORTANT]
> **Important**
>
>Since we need to develop the long-term distribution $F_{X\hspace{0.28em}3hr\hspace{0.28em}max}(x(h,t))$
>1) Short-term (3 hour) statistics for linear waves (linear responses) for given $Hs$ and $Tp$.
>2) Long-term joint distribution of $Hs$ and $Tp$. 
>3) Estimate the $q$ annual exceedance probability value of the 3-hour maxima.
>
>To have a better understanding on this, we can say that we are using the short-term (3 hour) statistics of characteristic load plus the long-term sea state descriptions to estimate the long term statistics of characteristic load.

