

![|600](Figs/mechanical_number_genrator.png)

**Monte Carlo simulations** or called **Monte Carlo experiments**, refers to work by running a large number of randomized scenarios to approximate the likelihood of various outcomes. The detailed introduction can be found in [Monte Carlo method - Wikipedia](https://en.wikipedia.org/wiki/Monte_Carlo_method) . 


---
# **1. Background of Monte Carlo simulations** 


We use an example of using Monte Carlo simulations to estimate $\pi$ value. We randomly throw points in the square shape. And we count for the points inside the circle line. The $\pi$ is estimated using the number of points inside the circle divided by total number of points. 

![|400](Figs/monte_carlo_pi_lastFrame.png)

The code for this simulation goes as
```matlab
function monteCarloPi()

% Monte Carlo Pi Estimation with Animation
% Set up the figure

set(0, 'defaultfigurecolor','w')
figure('Position', [100, 100, 600, 600]);
axis equal;
axis([0 1 0 1]);
hold on;

% Draw the quarter circle
th = 0:pi/50:pi/2;
xunit = cos(th);
yunit = sin(th);
plot(xunit, yunit, 'k', 'LineWidth', 2);

% Initialize variables
numPoints = 10000;
pointsInside = 0;
estimates = zeros(1, numPoints);

% Create GIF file
filename = 'monte_carlo_pi.gif';
delayTime = 0.01;

for i = 1:numPoints
    % Generate random points
    x = rand();
    y = rand();
    
    % Check if point is inside the quarter ci[[Assignment 2026-5 solution]]rcle
    if x^2 + y^2 <= 1
        pointsInside = pointsInside + 1;
        plot(x, y, 'b.', 'MarkerSize', 10);
    else
        plot(x, y, 'r.', 'MarkerSize', 10);
    end
    
    % Calculate current pi estimate
    estimates(i) = 4 * pointsInside / i;
    
    % Update title with current estimate
    title(sprintf('Monte Carlo Pi Estimation\nCurrent estimate: %.4f', estimates(i)));
    
    % Capture the plot as an image
    frame = getframe(gcf);
    im = frame2im(frame);
    [imind,cm] = rgb2ind(im,256);
    
    % Write to the GIF File
    if i == 1
        imwrite(imind,cm,filename,'gif', 'Loopcount',inf, 'DelayTime',delayTime);
    else
        imwrite(imind,cm,filename,'gif','WriteMode','append', 'DelayTime',delayTime);
    end
    
    % Update the plot every 100 points (for performance)
    if mod(i, 100) == 0
        drawnow;
    end
end

% Plot the convergence of the estimate
figure;
plot(1:numPoints, estimates, 'b-');
hold on;
plot([1 numPoints], [pi pi], 'r--');
xlabel('Number of Points');
ylabel('Estimated Value of Pi');
title('Convergence of Pi Estimate');
legend('Estimate', 'Actual Pi');

% Display final estimate
fprintf('Final Pi estimate: %.6f\n', estimates(end));

end
```


## *Utility:*

**Business**
Business leaders use Monte Carlo methods to project realistic scenarios when making decisions. For example, a marketer needs to decide whether it's feasible to increase the advertising budget for an online yoga course. They could use the Monte Carlo mathematical model on uncertain factors or _variables_ such as the following:
- Subscription fee
- Advertising cost
- Sign-up rate 
- Retention 

The simulation would then predict the impact of changes on these factors to indicate whether the decision is profitable. 


**Finance**
Financial analysts often make long-term forecasts on stock prices and then advise their clients of appropriate strategies. While doing so, they must consider market factors that could cause drastic changes to the investment value. As a result, they use the Monte Carlo simulation to predict probable outcomes to support their strategies.

**Online gaming**
Strict regulations govern the online gaming and betting industry. Customers expect gaming software to be fair and mimic the characteristics of its physical counterpart. Therefore, game programmers use the Monte Carlo method to simulate results and ensure a fair-play experience.

**Engineering**
Engineers must ensure the reliability and robustness of every product and system they create before making it available to the public. They use Monte Carlo methods to simulate a product’s probable failure rate based on existing variables. For example, mechanical engineers use the Monte Carlo simulation to estimate the durability of an engine when it operates in various conditions.


## *Principle*
The main idea behind Monte Carlo simulation is that repeated random sampling is relied to obtain numerical results.
- Monte Carlos Methods are stochastic techniques.
- Rely on repeated random sampling to obtain numerical results.
- Often used in problems when it’s difficult to use other approaches.
- Mainly used in optimization, numerical integration, generating draws from a probability distribution.




---
# **2. Random number generator** 

## *Random Number:*

Randomness is deemed as one nature of the world. We use the random numbers with such properties:
- Uniformly distributed
- Uncorrelated
- Unpredictable


## *Pseudo Random Numbers*

- Truly random numbers cannot be generated on a computer
- Pseudo random numbers follow a well defined algorithm, thus predictable and repeatable
- Have nearly all the properties of true random numbers


**Linear congruential generator:**
It is one of the earliest and fastest algorithm

$$x_{n+1} = (ax_n + c)\mod m$$

where $0\leq x_n \leq m$, m is the modulus, a is a multiplier, c is increment.  These are integers.
This requires choices of $a, c$ and $m$ must be done with respect to special consideration

> [!NOTE]
> **Example**
>
>*MATLAB:*
>    "rand" function: Uniformly distributed random numbers between [0, 1]
>    "randi" function: random integers from the uniform distribution.
> 



MATLAB example:
```matlab
%% Random numbers using "randn" ###########################################

clc
%rng() % uncomment this to setup fixed random seed
r0 = randn(); % generate one float random number
disp('-----------------------------------------------------')
disp('r0 is')
disp(r0);

r1 = randn(1,5); % generate 5 float random number
% arranged in a row
disp('-----------------------------------------------------')
disp('r1 is')
disp(r1);

r2 = randn(5,1); % generate 5 float random number
% arranged in a column
disp('-----------------------------------------------------')
disp('r2 is')
disp(r2);

r3 = randn(5,5); % generate 5x5 float random number
% arranged in a 5x5 2D array
disp('-----------------------------------------------------')
disp('r3 is')
disp(r3);
```


```matlab
%% Random numbers using "randi" ###########################################
clc

r0_int = randi(100); % generate an integer random number in [0, 100]
% displace the result
disp('-----------------------------------------------------')
disp('r0_int is')
disp(r0_int);

r1_int = randi([90,100]); % generate an integer random number in [90, 100]
% displace the result
disp('-----------------------------------------------------')
disp('r1_int is')
disp(r1_int);

r2_int = randi(100,1,5); % generate 5 i integer random number in [0, 100]
% arranged in a row
disp('-----------------------------------------------------')
disp('r2_int is')
disp(r2_int);

r3_int = randi(100,5,1); % generate 5 i integer random number in [0, 100]
% arranged in a column
disp('-----------------------------------------------------')
disp('r3_int is')
disp(r3_int);

r4_int = randi(100,5); % generate 5 i integer random number in [0, 100]
% arranged in a column
disp('-----------------------------------------------------')
disp('r4_int is')
disp(r4_int);

r5_int = randi([90,100],5); % generate 5 i integer random number in [0, 100]
% arranged in a column
disp('-----------------------------------------------------')
disp('r5_int is')
disp(r5_int);

```


```matlab
%% Random numbers use rand() ###########################################

%rng() % uncomment this to setup fixed random seed

r0 = rand(); % generate one float random number in [0,1]
disp('-----------------------------------------------------')
disp('r0 is')
disp(r0);

r1 = rand(1,5); % generate 5 float random number in [0,1]
                 % arranged in a row
disp('-----------------------------------------------------')
disp('r1 is')
disp(r1);

r2 = rand(5,1); % generate 5 float random number in [0,1]
                 % arranged in a column
disp('-----------------------------------------------------')
disp('r2 is')
disp(r2);

r3 = rand(5,5); % generate 5x5 float random number in [0,1]
               % arranged in a 5x5 2D array
disp('-----------------------------------------------------')
disp('r3 is')
disp(r3);
```






---
# **3. Random number generator for non-uniform distributions** 

> [!NOTE]
> **Question**
>
>If we have a known distribution function, how can we generate a realization of a random variable with known distribution function?

We take an arbitrary CDF function as $F_X(x)$.  

![](Figs/example_CDF2generator.png)
Since we know the $F_X(x)$ expression, which means that we know the parameters inside, but we would like to re-build the physics using this. Since in real world, the observation of $X$ has probability distribution, we randomly generate a probability as $u_i$ and that probability will be looked up to a value $x_i$. 

For short, the procedure should include:
- Generate random number, $u_i$, between $0$ and $1$.
- Calculate corresponding values $x_i$ using the inverse of $CDF$ function. 
- Repeating the previous steps N times results in a sample of size N for given distribution.

> [!IMPORTANT]
> **Important**
>
>We treat the $F_X(x)$  as uniformly distributed between 0 and 1!





---
# **Monte Carlo simulation in statistical inference**


![|400](Figs/example_PPGumbel.png)

In the chapter of [[Statistical Inference]], we learned about using sample data to estimate the probability functions.  The procedure for short can be

> [!NOTE]
> **Note**
>
>*Procedure:*
>1) Selecting probabilistic models
>2) Fitting the selected model with available data ( estimation of parameters)
  >    - Method of moments
  >    - Method of maximum likelihood


However, some challenges exist in establishing a comprehensive probability model. 

> [!CAUTION]
> **Caution**
>
>*Challenges:*
>- Availability of data is very important for establishing a probabilistic model.
>- The data sample in most cases is of limited size.
>- The limited data size introduces statistical uncertainties.

It is important to quantify the statistical uncertainties. For this purpose, Monte Carlo simulation is very useful.

> [!IMPORTANT]
> **Important**
>
> *Steps:*
>1) Apply statistical inference, fit the original sample (size N) and estimate parameters for the chosen distribution.
>2) Assume the fitted model is a correct model
>3) Use Monte Carlos simulation to generate a new sample of the same size N.
>4) Consider the new sample, fit the new sample with chosen distribution and estimate new parameters. (refer to statistical inference)
>5) Repeat steps (3-4) M times (e.g, M=100) to assess the uncertainties of the fitted model. (calculate the confidence intervals)


![](Figs/example_improveUsingMC.png)

If we had done 1000 samples and fitted a Gumbel model to each of the samples, we would have 1000 observations of the Gumbel parameters. If we take the average and it is close to the previously known value, we can say that for sample size 20 estimator is unbiased.


---
# Monte-Carlo simulation in short-term analysis










---
# Monte-Carlo simulation in long-term analysis





