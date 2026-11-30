

If we have already obtained the power spectrum of response $Y$ as $S_{YY}(\omega) = |H(\omega)|^2 S_{XX}(\omega)$, with given pair of $H_s, T_p$, each sea state yields a known $S_{XX}(\omega)$, and we get the corresponding $S_{YY}(\omega)$ for that sea state. We can create many time series under given $H_s, T_p$. Each time series is 3-hour length, typically.

> [!TIP]
> **Hint**
>
> ![](../10_short%20term%20and%20long%20term%20statisitcs/Figs/Screenshot%202025-10-29%20at%2012.58.35.png)


#### (a)
For any realization (possible time series) of $Y(t)$, we can observe that it has crests. The height of those crests is the so-called global crest height $C_G$. If the process is Gaussian, the crest height $C_G$ will follow a Rayleigh distribution as $F_{C_G}(c) = 1 - \exp\left\lbrace-\tfrac{1}{2}\left(\frac{c}{\sigma_Y}\right)^2\right\rbrace$.  
As an example, we have $\sigma_Y = 2.25$.  
If in a 3-hour time window we have 1253 observed crest heights, how can we find the 3-hour maximum $Y$ (which is the same as 3-hour maximum $C_G$)?


#### (b)
We further approximate $F_{Y_{\text{3hrmax}}}(y)$ with a distribution function, such as Gumbel’s distribution. The CDF of a Gumbel distribution is
$F_Y(y) = \exp\lbrace-\exp[-(y-\alpha)/\beta]\rbrace$.
Such a probability function suits well for extremes.

Important characteristics:
- Expected value: $\mathbb{E}[Y] = \alpha + 0.5722\thinspace\beta$
- Standard deviation: $\mathop{\mathrm{STD}}\nolimits[Y] = 1.28255\thinspace\beta$

**How is the Gumbel probability paper constructed?**

