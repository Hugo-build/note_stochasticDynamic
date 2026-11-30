

### Gaussian Process and Rayleigh distribution

In short term, the wave properties are usually determined by $Hs$ and $Tp$, with a given wave spectrum (Jonswap, PM...). And we can obtain linear irregular wave at a given location as

$$\zeta(t) = \sum_{j=1}^n \zeta_{aj} \cos(\omega_jt -\theta),\hspace{0.28em} (j = 1,2,...,n)$$

We need to make some assumptions here
The assumptions include:
- Stationary and  zero mean Gaussian process
- Narrow-banded process


A narrow band stochastic process has the following properties:
- Only positive maxima
- Only 1 maxima for each zero up-crossing
- There are fewer maxima within a specific time interval



If we have linear irregular wave at a given location as

$$\zeta(t) = \sum_{j=1}^n \zeta_{aj} \cos(\omega_j t-\theta),\hspace{0.28em} (j = 1,2,...,n)$$

The $\zeta(t)$ is a sum of many independent random components, and none of the components dominates over the others. We use a zero-mean Gaussian distribution to describe such a process.

$$f_{Z}(\zeta) =  \frac{1}{\sqrt{2\pi}\sigma_Z} exp\lbrace -\frac{1}{2} (\frac{\zeta}{\sigma_Z})^2\rbrace, \hspace{0.28em}\hspace{0.28em}\hspace{0.28em} -\infty<\zeta<\infty$$

### The distribution of global maxima ($C_G$)

If the process is assumed to be narrow-banded, the distribution of crest height (global crest height), noted as $C_G$ (can be also understood as global crest height), is found as a Rayleigh distribution. 

The PDF goes as

$$f_{C_G}(c) = \frac{c}{\sigma_Z^2}e^{-c^2/(2\sigma_Z^2)}$$

The CDF goes as

$$F_{C_G}(c) = 1-e^{-c^2/(2\sigma_Z^2)}$$

The only parameter of the Rayleigh PDF and CDF is the $\sigma_Z$ - the standard deviation of the wave elevation at a given location, the parameter in the Gaussian distribution. It is also the square root of 0th spectral moment.

$$\sigma_Z = \sqrt{Var{[Z(t)]}} = \sqrt{m_{Z,0}}$$

### The distribution of largest global maxima ($C_N$)

With the assumption of narrow-banded process, if there are $N$ global maxima, there will be $N$ zero-up-crossings. The zero-up-crossing period can be estimated from the wave spectrum as

$$t_z = 2\pi \sqrt{\frac{m_{Z,2}}{m_{Z,0}}} $$

If there is 3 hour duration accounted for the short-term period, the number of global maxima can be found as

$$N = \frac{10800}{t_{Z}}$$

The distribution of the largest global maxima ($C_N$: the largest over $N$ crests) can be developed as

$$
\begin{aligned}F_{C_N}(c) = P[C_N\leq c] = P[\text{All of the}\hspace{0.28em} N \hspace{0.28em} C_G\leq c]\\
= P[(C_{G1}\leq c)\cap(C_{G2}\leq c) \cap...\cap(C_{GN}\leq c)] \
\end{aligned}
$$

We have the assumptions:
- All global maxima are Rayleigh distributed identically
- All global maxima are independent from each other.

With the two assumptions, we can further have 

$$
\begin{aligned}F_{C_N}(c) &= P[C_N\leq c] = P[\text{All of the}\hspace{0.28em} N \hspace{0.28em} C_G\leq c]\\
&= P[(C_{G1}\leq c)\cap(C_{G2}\leq c) \cap...\cap(C_{GN}\leq c)] \\
&= P[(C_{G1}\leq c)]\cdot P[(C_{G1}\leq c)] \cdot P[(C_{G1}\leq c)]  \cdot... \cdot P[C_{GN}\leq c)]\\
&= F_{C_G}(c)^N =  [1-e^{-c^2/(2\sigma_Z^2)}]^N
\end{aligned}
$$


> [!NOTE]
> **Example**
>
>For a wave of Jonswap spectrum ($Hs=6.0m$, $Hs=6.0m$, duration=$3h$), the three distributions mentioned above can be found as:
>
>![](Figs/distri3.png)
>
>It can be observed that the Rayleigh distribution for global maxima peaks towards the upper tail of the Gaussian distribution. And the distribution of the largest N maxima peaks at the very far upper tail of the Gaussian distribution. 
>When you scope at the largest values of a process, the distribution is no longer the same as the distribution of the process. It resamples only among the large values of the process.



