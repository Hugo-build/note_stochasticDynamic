
# Motivations

1) Learn about the physics behind the modeling of waves.
2) Lean about modeling wave from a given spectrum.

![|500](Figs/Example_irregWave.jpeg)

---
# **1. Introduction to linear wave theory**

### Linear potential flow theory

> [!TIP]
> **Hint**
>
>We use bold highlighting to denote variable as a vector, such as $\mathbf{V}$, or alternatively we can use a  "$\;\vec{}\;$"  mark to decorate a letter to note a vector, such as $\vec{V}$
>
>The Laplace operator $\nabla$, which is in a vector form. In a 3 dimensional vector space  $\mathbb{R}^3$(with an $Oxyz$ cardinal coordinate). 
>$$\nabla = \left[\begin{array} \\ \frac{\partial}{\partial x}\\ 
>                                  \frac{\partial}{\partial y}\\ 
>                                  \frac{\partial}{\partial z}   \end{array}\right]$$ 
>If $\mathbf{i},\mathbf{j},\mathbf{k}\in \mathbb{R}^3$ calibrate a group of base vectors in the directions of $x,y,z$ axis, and $\phi$ is a scalar, we can write                                  
>$$\nabla \phi = \left[\begin{array} \\ \frac{\partial \phi}{\partial x}\\ 
>                                  \frac{\partial \phi}{\partial y}\\ 
>                                  \frac{\partial \phi}{\partial z}   \end{array}\right] = \frac{\partial \phi}{\partial x}\mathbf{i}+\frac{\partial \phi}{\partial y}\mathbf{j} + \frac{\partial \phi}{\partial z}\mathbf{j}$$ 
> If   $\mathbf{V}$ is a vector, and $\mathbf{V}\in \mathbb{R}^3$.
> 
>$$\nabla \cdot \mathbf{V} =  \frac{\partial V_x}{\partial x} + \frac{\partial V_y}{\partial y} +   \frac{\partial V_z}{\partial z}$$ 
>And 
>$$\nabla^2=\nabla \cdot \nabla = \frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} +   \frac{\partial^2}{\partial z^2}$$
>$$\nabla^2 \mathbf{V} = \nabla(\nabla \cdot \mathbf{V}) - \nabla \times (\nabla \times \mathbf{V})$$


Potential flow **assumption**:


- <span style="color:rgb(112, 48, 160)">Assumption 1</span>: Fluid is Incompressible
$$\nabla \cdot V = 0$$
- <span style="color:rgb(112, 48, 160)">Assumption 2</span>: Fluid is irrotational
$$\nabla \times V = 0$$

$$\begin{aligned}
\mathbf{V}= \nabla \phi = \left[\begin{array} \\ \frac{\partial \phi}{\partial x}\\ 
                                \frac{\partial \phi}{\partial y}\\ 
                                 \frac{\partial \phi}{\partial z}   \end{array}\right] =&  \frac{\partial \phi}{\partial x}\mathbf{i}+\frac{\partial \phi}{\partial y}\mathbf{j} + \frac{\partial \phi}{\partial z}\mathbf{k}\\
                                =\left[\begin{array} \\ 
                                u\\ 
                                v\\ 
                                 z  \end{array}\right] =& =u\mathbf{i}+v\mathbf{j}+w\mathbf{k}
                                 \end{aligned}$$

- <span style="color:rgb(112, 48, 160)">Assumption 3</span>: Fluid is inviscid
$$\mu = 0$$

With the incompressible and irrotational assumption, we can get a ==Laplace's equation== as 
$$\nabla^2 \phi = 0$$
And the pressure field follows a ==Bernoulli's equation== with the assumption of being inviscid:
$$\frac{\partial \phi}{\partial t} + \frac{P}{\rho} + gz = 0$$


![|600](Figs/potentialWave.png)

We have the **boundary conditions** with linear assumptions as:

- **Free surface condition ($z = \eta$)**:
1) *Kinematic*
  $$\frac{\partial \phi}{\partial z} = \frac{\partial \eta}{\partial t}$$
  
  2) *Dynamic*
  $$\frac{\partial \phi}{\partial t} + g\eta = 0; \; z=0$$
- **Sea bottom condition**:
$$\frac{\partial \phi}{\partial z} = 0; \; z=-d$$

- **Far field condition: Waves are out-going**:
$$\lim_{r \to \infty} \phi = u_{\infty}x + v_{\infty}y + w_{\infty}z $$$$\lim_{r \to \infty} \nabla\phi = u_{\infty}\mathbf{i} + v_{\infty}\mathbf{j} + w_{\infty}\mathbf{k}$$
$$\lim_{r \to \infty} \begin{pmatrix} u \\ v \\ w \end{pmatrix} = \begin{pmatrix} u_{\infty} \\ v_{\infty} \\ w_{\infty} \end{pmatrix}$$



### Wave modeling

> [!NOTE]
> **Quote**
>
>Can also check https://en.wikipedia.org/wiki/Dispersion_(water_waves)

With an $Oxyz$ cardinal coordinate, a linear surface wave function in 1D can be noted as
$$\zeta(x,t) = \zeta_a sin(\omega t -kx+\epsilon)$$
This is the production after solving Laplace's equation analytically.
An illustration of such a sine wave is 
![|400](Figs/SinWaveDraw.png)

The wave propagate in the positive $x$ direction. 
![|250](Figs/wavePropgate.png)

In the equation, 

- $\zeta$ is the wave elevation;
- $\zeta_a$ is the wave amplitude;
- $\omega$ is the wave frequency in $[rad/s]$, and $\omega = \frac{2 \pi}{T}$;
- $\lambda$ is the wave length;
- $k$ is the wave number, $k=\frac{2\pi}{\lambda}$

we also have that
- $h$ is the water depth

The free surface of ocean wave is regarded as a dispersive media, where the water particles are propagating on the wave surface. The gravity and surface tension act as the restoring forces. The wave at different wave lengths travels at different phase speeds. This frequency dispersion follows the **dispersion relationship**.

A so-called **dispersion relationship** for linear waves can be found as
$$\omega^2 = gk\; \tanh(\frac{2\pi h}{\lambda})$$
$$\omega^2 = gk\; \tanh(kh)$$

When $h\geq \frac{1}{2}\lambda$, the waved area can be deemed as a deep-water location. The dispersion relationship for a deep water scenario can be found as 
$$\omega^2 = gk$$
when $h\leq \frac{1}{20}\lambda$, the waved area can be considered as shallow-water area. The dispersion relationship for a shallow water case can be simplified to
$$\omega^2 = ghk^2$$


---
# **2. From regular waves to irregular waves**

We monitor at a fixed position, which is defined as $(0,0,0)$ in  an $Oxyz$ cardinal coordinate.

1. A regular wave can be represented as $$\zeta(t) = \zeta_0 sin(\omega t +\epsilon)$$
![](Figs/Ex_lregWave2IrregWave.png)

.
2. An irregular wave is a ==sum of multiple== regular waves: 
$$\zeta(t) = \sum_{i=1}^{\infty} \zeta_{ai} \;sin(\omega_i t +\epsilon_i)$$

Each regular wave component can be found from the wave spectrum. And We superpose them linearly to produce the irregular waves. 

![|600](Figs/spectrum2real.png)


> [!TIP]
> **Hint**
>
>The wave spectrum is a power spectrum, describing the energy distribution against corresponding frequencies. 
>
>Under linear assumptions, regular waves of different frequencies are superposed to form the irregular wave field. 
>
The linear wave assumption holds wide practices in marine and offshore designs. 

We learned the relationship between power spectrum and auto-correlation in [[Spectral Density]] as 
$$S_{XX}(\omega) = \frac{1}{2\pi} \int_{-\infty}^{\infty} R_{XX}(\tau)e^{-i\omega \tau} d\tau$$

The zeroth order spectral moment is found to be equal to the variance of a stationary process.

$$\begin{aligned}m_{XX}^{(0)} =& \int_{-\infty}^{\infty} \omega^0 S_{XX}(\omega)d\omega \\
=& \int_{-\infty}^{\infty} \omega^0 S_{XX}(\omega)e^{i\omega 0}d\omega\\
=& \int_{-\infty}^{\infty} S_{XX}(\omega)e^{i\omega 0}d\omega\\
=& R_{XX}(0)\\
=& E[X(t)X(t+0)] = E[X(t)^2]\\
=&Var[X(t)] + E[X(t)]^2\\
\\
& \text{for a zero mean stationary process } X(t)\\
\\
=&Var[X(t)] = \sigma_X^2
\end{aligned}$$
If we differentiate $m_{XX}^{(0)}$ over $\omega$,
$$\frac{d m_{XX}^{(0)}}{d \omega} = \frac{d \sigma_X^2}{d \omega} =  S_{XX}(\omega)$$
We can further have
$$ d \sigma_X^2  = S_{XX}(\omega) d\omega$$
This means that each frequency-corresponded component  in the spectrum equals to the standard deviation of that component. For a cosine wave component of that frequency, the variance is found to be relavant to the wave's amplitude.
$$d\sigma_X^2  = \frac{1}{2}d \zeta_a^2$$
$$2S_{XX}(\omega) d\omega = d \zeta_a^2$$

> [!NOTE]
> **Question**
>
>Since we need a spectrum to get the numerical wave field, how is a wave spectrum defined? What kinds of spectrum do we have?


---
# **3. Wave spectrum**


> [!IMPORTANT]
> **Important**
>
> An example spectrum
> ![|300](Figs/exSpec.png)
> **Significant wave height:**
> $H_s$ or $H_{1/3}$ [m] 
> (defined as mean of the 1/3 highest waves), $H_s = 4\sqrt{m_{Z,0}}$	
>
**Spectral peak period:** 
$T_p$  [s]	
>
**Spectral peak frequency:** 
$\omega_p = \frac{2 \pi}{T_p}$ , $f_p = \frac{\omega_p}{2\pi}$	
>
**Zero up-crossing period:** 
$t_{m02} = 2 \pi \sqrt{\frac{m_{Z,0}}{m_{Z,2}}}$
>
**The kth spectral moments:**
$m_{Z,k} = \int_0^{\infty} \omega^k S_{ZZ}(\omega) d\omega$
>
**Other parameters (for some spectral models):** 
Spectral peak enhancement factor, 
 spectral width parameter




### Spectral Characteristics

For simplicity, wave spectrums can be characterized by their:

*   **Significant Wave Height (Hs)**: A measure of the average height of the highest 1/3 waves.
*   **Peak Frequency (Tp)**: The frequency at which most energy is concentrated.
*   **Frequency Range**: The range of frequencies over which energy is distributed.


**Wave-Directional Spectra**
In some cases, wave spectra can be directional, meaning they have a specific direction associated with each frequency. These are known as wave-directional spectrums. They're particularly important for studying coastal dynamics and ocean currents.


Here's an example code to generate a JONSWAP spectrum using $Hs$ and $Tp$:
```matlab
% Parameters
Hs = 4;         % Significant wave height (m)
Tp = 10;        % Peak period (s)
gamma = 3.3;    % Peak enhancement factor

% Generate frequency array
f = 0:0.01:1;

% Calculate JONSWAP spectrum coefficients
alpha = 0.0081;
sigma = zeros(size(f));
sigma(f <= 1/Tp) = 0.07;
sigma(f > 1/Tp) = 0.09;

A = exp(-(f*Tp - 1).^2 ./ (2*sigma.^2));

% Calculate spectrum
S = alpha*Hs^2*Tp^(-4)*f.^(-5).*exp(-5/4*(f*Tp).^(-4)).*gamma.^A;
```



| Wave type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| An example of typical wind seas<br><br>![\|300](Figs/WindWaveEx.jpg)<br><br><br>(is a [surface wave](https://en.wikipedia.org/wiki/Surface_wave "Surface wave") that occurs on the [free surface](https://en.wikipedia.org/wiki/Free_surface "Free surface") of [bodies of water](https://en.wikipedia.org/wiki/Body_of_water "Body of water") as a result of the [wind](https://en.wikipedia.org/wiki/Wind "Wind") blowing over the water's surface.<br><br>Wind waves have a certain amount of [randomness](https://en.wikipedia.org/wiki/Randomness "Randomness"): subsequent waves differ in height, duration, and shape with limited predictability. They can be described as a [stochastic process](https://en.wikipedia.org/wiki/Stochastic_process "Stochastic process"), in combination with the physics governing their generation, growth, propagation, and decay – as well as governing the interdependence between flow quantities such as the [water surface](https://en.wikipedia.org/wiki/Free_surface "Free surface") movements, [flow velocities](https://en.wikipedia.org/wiki/Flow_velocity "Flow velocity"), and water [pressure](https://en.wikipedia.org/wiki/Pressure "Pressure"). The key [statistics](https://en.wikipedia.org/wiki/Statistic "Statistic") of wind waves (both seas and swells) in evolving [sea states](https://en.wikipedia.org/wiki/Sea_state "Sea state") can be predicted with [wind wave models](https://en.wikipedia.org/wiki/Wind_wave_model "Wind wave model").) |
| <br>A example of typical swell seas<br><br>![\|300](Figs/SwellWaveEx.jpg)<br><br><br>(is a series of [mechanical waves](https://en.wikipedia.org/wiki/Mechanical_waves "Mechanical waves") that propagate along the interface between water and air under the predominating influence of gravity, and thus are often referred to as [surface gravity waves](https://en.wikipedia.org/wiki/Gravity_wave "Gravity wave"))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |


In oceanography, a wave spectrum is a mathematical representation of the distribution of energy among various frequencies or wavelengths in an ocean surface. Different types of waves have distinct spectral characteristics.

1. **JONSWAP Spectrum family**: The Joint North Sea Wave Project (JONSWAP) spectrum is a widely used model for predicting wave spectra in the North Sea and other regions with similar conditions. It was developed based on measurements from the JONSWAP experiment.
2. **Pierson-Moskowitz Spectrum family**: This spectrum is another commonly used model, particularly for deep-water conditions. It's based on observations of waves in the North Atlantic Ocean.
3. **Torset Haugen Spectrum**: This spectrum is to account for both wind waves and swell waves.



### <span style="color:rgb(112, 48, 160)">Common Ocean Wave Spectrum Formulas</span>


> [!IMPORTANT]
> **Notes on Usage**
>
>- All spectra are typically expressed in terms of $m^2/Hz$ or $m^2/rad$
>- Choice of spectrum depends on:
>	- Sea state (developing/fully developed)
>	- Water depth
>	- Geographical location
>- Required accuracy
>- Parameters should be calibrated based on local wave measurements when possible

##### <span style="color:rgb(0, 176, 240)">1. Pierson-Moskowitz Spectrum (1964)</span>
For fully developed seas, the Pierson-Moskowitz spectrum is defined as:

$$S_{PM}(ω) = \frac{αg^2}{ω^5} \exp\left(-β\left(\frac{ω_p}{ω}\right)^4\right)$$

where:
- $α = 0.0081$ (Phillips constant)
- $β = 0.74$
- $ω$ is the wave frequency
- $ω_p$ is the peak frequency
- $g$ is the gravitational acceleration

##### <span style="color:rgb(0, 176, 240)">2. JONSWAP Spectrum</span>
The JONSWAP (Joint North Sea Wave Project) spectrum is an extension of the PM spectrum:

$$S_J(ω) = αg^2ω^{-5}\exp\left(-\frac{5}{4}\left(\frac{ω}{ω_p}\right)^{-4}\right)γ^{\exp\left(-\frac{(ω-ω_p)^2}{2σ^2ω_p^2}\right)}$$

where:
- $γ$ is the peak enhancement factor (typically 1-7, often 3.3)
- $σ$ is the spectral width parameter
  - $σ = 0.07$ for $ω ≤ ω_p$
  - $σ = 0.09$ for $ω > ω_p$

##### <span style="color:rgb(0, 176, 240)">3. Bretschneider Spectrum</span>
Bretschneider spectrum is also known as the Modified Pierson-Moskowitz spectrum:

$$S_B(ω) = \frac{5}{16}H_s^2\frac{ω_p^4}{ω^5}\exp\left(-\frac{5}{4}\left(\frac{ω_p}{ω}\right)^4\right)$$

where:
- $H_s$ is the significant wave height
- $ω_p = 2π/T_p$ is the peak frequency
- $T_p$ is the peak period

##### <span style="color:rgb(0, 176, 240)">4. TMA Spectrum</span>
The TMA spectrum is a modification of the JONSWAP spectrum for finite water depth:

$$S_{TMA}(ω) = S_J(ω)Φ(ω,h)$$

where:
- $Φ(ω,h)$ is the depth function:
$$Φ(ω,h) = \frac{\tanh^2(kh)}{1 + \frac{2kh}{\sinh(2kh)}}$$
- $k$ is the wave number
- $h$ is the water depth



##### <span style="color:rgb(0, 176, 240)">5. Ochi-Hubble Spectrum</span>
A six-parameter double-peak spectrum:

$$S_{OH}(ω) = \sum_{j=1}^2 \frac{1}{4}H_{sj}^2\frac{ω_j^4}{ω^5}\exp\left(-\frac{4}{λ_j}\left(\frac{ω_j}{ω}\right)^4\right)$$

where:
- $H_{sj}$ is the significant wave height for each peak
- $ω_j$ is the modal frequency for each peak
- $λ_j$ is the shape parameter for each peak
- $j = 1,2$ represents the lower and higher frequency peaks



##### <span style="color:rgb(0, 176, 240)">6. Torsethaugen Spectrum</span>
The Torsethaugen spectrum is a double-peaked spectrum that represents the combination of wind-sea and swell. It's expressed as the sum of two modified JONSWAP spectra:

$$S_{T}(ω) = S_w(ω) + S_s(ω)$$

where $S_w(ω)$ represents wind-sea and $S_s(ω)$ represents swell. Each component is given by:

$$S_i(ω) = \frac{E_i}{ω_i}G_i(ω)γ_i^{\exp\left(-\frac{(ω-ω_i)^2}{2σ_i^2ω_i^2}\right)}$$

where:
- $i$ denotes either wind-sea $(w)$ or swell $(s)$
- $G_i(ω)$ is the basic shape function:
$$G_i(ω) = A_iω^{-4}\exp\left(-B_i\left(\frac{ω_i}{ω}\right)^4\right)$$

The energy distribution between primary and secondary peaks is determined by:

$$E_p = \begin{cases}
E_{total} & \text{if } T_p ≥ T_f \\
E_{total}(T_p/T_f)^2 & \text{if } T_p < T_f
\end{cases}$$

$$E_s = E_{total} - E_p$$
where:
- $T_f$ is a reference period: $T_f = 6.6\sqrt{H_s/g}$
- $E_{total}$ is the total energy: $E_{total} = H_s^2/16$
- $γ_i$ is the peak enhancement factor
- $σ_i$ is the spectral width parameter
- $A_i, B_i$ are shape parameters

The peak periods for wind-sea and swell components are:

For $T_p ≥ T_f$ (swell-dominated):
$$T_w = T_f\left(0.6 + 0.4\sqrt{1 - T_f/T_p}\right)$$
$$T_s = T_p$$

For $T_p < T_f$ (wind-dominated):
$$T_w = T_p$$
$$T_s = T_f\left(1.2 + 0.2\sqrt{T_p/T_f}\right)$$

The spectral parameters ($A_i, B_i, γ_i, σ_i$) are determined through empirical relationships based on the significant wave height $H_s$ and peak period $T_p$.

> [!NOTE]
> **Note**
>
>Additional Note on Torsethaugen Spectrum:
>- Particularly suitable for Norwegian waters and similar environments
>- Effective for describing mixed sea states with both wind-sea and swell
>- Parameters are configued based on extensive measurements from the Norwegian Continental Shelf
>- Valid for: $2m ≤ H_s ≤ 12m$ and $4s ≤ T_p ≤ 20s$






---
# **4. Model ocean waves as stochastic process (Cosine Method)**

### Step 1: Divide the wave spectrum into N components

we can form the wave elevation of the irregular wave as a superposition of regular waves in different frequencies. Each component corresponds to a regular wave realization. And we divide the spectrum into  $N$ components from a very small frequency $\omega_1$ (close to 0) until $\omega_N$ which approaches $\infty$.

If we have a wave spectrum, for example Jonswap spectrum $S(\omega)$.  And we define a vector $\vec{\omega} \in \mathbb{R}^{1\times N}$.
$$\vec{\omega} = [\omega_1, \omega_2,\; ..., \omega_N]$$
 And we can have a vector $\vec{S(\omega)}$, 
$$\vec{S(\omega)} = [S(\omega_1),S(\omega_2),\;...,S(\omega_N)]$$
The variance of a wave time series equals to the differentiation zero-order spectra moment, 
$$\vec{\sigma_{\zeta}^2} = \vec{S(\omega)}d\omega $$
And we have the wave amplitude $\vec{\zeta_a}\in \mathbb{R}^{1\times N}$.  
$$\vec{\zeta_a} = \sqrt{2\vec{S(\omega)}d\omega}$$


![|600](Figs/divide_spectrum.png)

we can form the wave elevation of the irregular wave as a superposition of regular waves in different frequencies.

For 2D wave profile, we focus on an $Oxz$ coordinate. We have
$$
\zeta(t; \;x,z) = \sum_{i=1}^{N}\zeta_{ai} e^{k_iz} \sin(k_i x +\omega_i t +\epsilon_i)
$$

For 3D wave profile, we focus on an $Oxyz$ coordinate. We have
$$
\zeta(t; \;x,y,z) = \sum_{i=1}^{N}\zeta_{ai} e^{k_iz} \sin(k_{xi} x + k_{yi} y +\omega_i t +\epsilon_i)
$$
$$\begin{aligned}k_{xi} = k_i \cos\beta_i\\
k_{yi} = k_i \sin\beta_i\end{aligned}$$

### Step 2 Generate phase angle for each component

Since we have $\vec{\omega} \in \mathbb{R}^{1\times m}$ and $\vec{\zeta_a}\in \mathbb{R}^{1\times m}$, we can correspondingly have  $\vec{k} \in \mathbb{R}^{1\times m}$, $\vec{k_x} \in \mathbb{R} ^{1 \times m}$ and  $\vec{k_y} \in \mathbb{R}^{1\times m}$. We also have $\vec{\epsilon} \in \mathbb{R}^{1\times m}$ which contains uniformly random numbers in $[0,2\pi]$. 
The random phase angle is generated using Pseudo random numbers mentioned in the chapter of [[Monte Carlo Simulations]] . For example, we use "rand()" function to generate random number in $[0,1]$, and the number should multiply a "$2\pi$". 

**2D irregular wave**
The wave has random phase angles in each component. 
$$
\zeta(t; \;x,z) = \sum_{i=1}^{N}\zeta_{ai} e^{k_iz} \sin(k_i x +\omega_i t +\epsilon_i)
$$
$$
\zeta(t; \;x,z) = \vec{\zeta_{a}}\odot \vec{e^{k_iz}} \cdot \sin(\vec{k} x + \vec{\omega} t +\vec{\epsilon})^T
$$
**3D irregular wave**

$$
\zeta(t; \;x,y,z) = \sum_{i=1}^{m}\zeta_{ai} e^{k_iz} \sin(k_{xi} x + k_{yi} y +\omega_i t +\epsilon_i)
$$
Or we note as
$$
\zeta(t; \;x,y,z) = \vec{\zeta_{a}}\odot \vec{e^{k z}} \cdot \sin(\vec{k_{x}} x + \vec{k_{y}} y +\vec{\omega} t +\vec{\epsilon})^T
$$
The mark "$\odot$" denotes the operation of element-wise multiplication.  


### Step 3 Simulated process

•The total simulation time $t_{max}$ should be less than repetition duration $T$.
•Time step ∆t should be small enough to make sure the sampling frequency is much higher than the target frequency. (Nyquist frequency)

Example of simulating and animating a 2D wave elevation can be found as: 
```matlab
% Parameters
Hs = 4;         % Significant wave height (m)
Tp = 10;        % Peak period (s)
gamma = 3.3;    % Peak enhancement factor
duration = 100; % Duration of simulation (s)
dt = 0.1;       % Time step (s)
dx = 1;         % Spatial step (m)

% Generate JONSWAP spectrum
f = 0.01:0.01:1;
omega = 2*pi*f;
alpha = 0.0081;
sigma = zeros(size(f));
sigma(f <= 1/Tp) = 0.07;
sigma(f > 1/Tp) = 0.09;

A = exp(-(f*Tp - 1).^2 ./ (2*sigma.^2));
S = alpha*Hs^2*Tp^(-4)*f.^(-5).*exp(-5/4*(f*Tp).^(-4)).*gamma.^A;

% Generate wave components
N = length(f);
a = sqrt(2*S.*0.01);
phase = 2*pi*rand(1,N);

% Create spatial and temporal grids
x = 0:dx:100;
t = 0:dt:duration;

% Preallocate surface elevation matrix
eta = zeros(length(x), length(t));

% Calculate surface elevation
for i = 1:length(t)
    for j = 1:length(x)
        eta(j,i) = sum(a.*cos(omega*t(i) - 2*pi*f*x(j) + phase));
    end
end

% Animate
figure;
for i = 1:length(t)
    plot(x, eta(:,i));
    axis([0 100 -Hs Hs]);
    title(['Time: ' num2str(t(i)) ' s']);
    xlabel('Distance (m)');
    ylabel('Surface elevation (m)');
    drawnow;
    pause(0.01);
end

```


The following graph demonstrates how the surface wave evolves against time, within a window of observation $[0m,100 m]$. 

![](Figs/Example_waveEvolving.png)