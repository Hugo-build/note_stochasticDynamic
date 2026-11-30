
# **Drag load distribution (simple case study)**


The wave elevation $Z$ is assumed to be following a Gaussian distribution. The Gaussian distribution is appropriate for the irregular linear airy waves.

We have the Gaussian distribution as:
$$f_Z(\zeta) = \frac{1}{\sigma\sqrt{2 \pi}} exp\{-\frac{1}{2}(\frac{\zeta-\mu}{\sigma})^2\}$$

If the wave is propagating in the $x$ direction, the wave particle velocity in $x$ direction can be found as
$$U = \omega Z$$
If do not consider the body motion of a column shape body, the drag load can be noted as
$$F_D = \frac{1}{2}\rho C_D\;A_x \left|U\right|U $$
> [!NOTE]
> **Question**
>
>Can you find out the distribution of  $F_D$?

> [!TIP]
> **Solution**
>
>We first find $f_U(u)$
>$$f_U(u) = f_Z(g^{-1}(u))\cdot|\frac{dz}{du}|$$
>$$g^{-1}(u) = \frac{u}{\omega}$$
>$$|\frac{dz}{du}| = \frac{1}{\omega}> 0,\; \text{since}\; \omega>0$$
>We further have:
>$$f_U(u) = f_Z(g^{-1}(u))\cdot|\frac{dz}{du}| = \frac{1}{\omega}f_Z(\frac{u}{\omega}) = \frac{1}{\omega}\frac{1}{\sigma\sqrt{2 \pi}} exp\{-\frac{1}{2}(\frac{\frac{u}{\omega}-\mu}{\sigma})^2\}$$
>
>For finding the distribution of $F_D$: $f_{F_D}(f_D)$
>$$f_{F_D}(f_D) = f_U(g^{-1}(f_D))\cdot|\frac{du}{df_D}|$$
>Let $\frac{1}{2}\rho C_D\;A_x = \alpha$, we know:
>$$g^{-1}(f_D) = \begin{cases}\sqrt{\frac{f_D}{\alpha}},\; U>=0\\
>\sqrt{-\frac{f_D}{\alpha}}, \; U<0 
>\end{cases} = \sqrt{|\frac{f_D}{\alpha}|}$$
>And 
>$$|\frac{du}{df_D}|=\begin{cases}\frac{1}{2 \alpha}({\frac{f_D}{\alpha}})^{-1/2},\; U>=0\\
>\frac{1}{2 \alpha}({-\frac{f_D}{\alpha}})^{-1/2}, \; U<0 
>\end{cases} = \frac{1}{2 \alpha}({|\frac{f_D}{\alpha}|})^{-1/2}$$
>Then, the distribution of $F_D$: $f_{F_D}(f_D)$ can be found as
>$$\begin{aligned}f_{F_D}(f_D) =& f_U(g^{-1}(f_D))\cdot|\frac{du}{df_D}|\\
>=& f_U(\sqrt{|\frac{f_D}{\alpha}|})\cdot \frac{1}{2 \alpha}({|\frac{f_D}{\alpha}|})^{-1/2}\\
>=&\frac{1}{\omega}\frac{1}{\sigma\sqrt{2 \pi}} exp\{-\frac{1}{2}(\frac{\frac{1}{\omega}\sqrt{|\frac{f_D}{\alpha}|}-\mu}{\sigma})^2\}\cdot \frac{1}{2 \alpha}({|\frac{f_D}{\alpha}|})^{-1/2}
>\end{aligned}$$

