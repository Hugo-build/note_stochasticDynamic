



![](../01_modeling%20floating%20system/Figs/FOWT_image.png)

#### (a) natural periods 

The overall mass of the FOWT, m is 7466 [tonnes].

For the system with catenary mooring lines, the horizontal restoring force vs. the surge motion can be characterized by

$$H(y) = -0.06 y^3 + 46y$$

The unit of horizontal restoring force H is [kN].

We found the FOWT has its surge motions at a steady position of y=10 m. Calculate the undamped natural frequency and natural period of the system.

> [!TIP]
> **Hint**
>
> We can use the local slope to calculate the stiffness as $k = \frac{d H(y)}{ d y}$!



#### (b) PSD of response
The damping ratio is 

$$
\zeta = \frac{c}{2m\omega_n} = 0.05
$$

Assume the time series of load $x(t)$ is a stochastic process with zero mean and known variance of 

$$
\sigma_X^2 = 2 \times 10^{10} \hspace{0.28em} [N^2].
$$

The spectral density function (single-sided spectrum) of  $X(t)$, $S_{XX}(\omega)$, is expressed as

$$
S_{XX}(\omega) =
\begin{cases}
2S_0, & 0 < \omega < 20 \\
0, & \text{elsewhere}
\end{cases}
$$

Calculate $S_0$ with the given information.
Afterwards, please calculate the spectral density function for  $S_{YY}(\omega)$ based on the transfer function.

