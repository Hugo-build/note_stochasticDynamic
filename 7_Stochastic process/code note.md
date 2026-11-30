


The example code (requires `Signal Processing ToolBox`) can be found as

```matlab
clc
clear 
close all
set(0,'defaultfigurecolor','w')

%% Auto-correlation

% frequency in sampling
fs = 10;           % sampling frequency set to 10 Hz
dt = 1/fs;         % sampling time interval
tspan = 0:dt:100;  % Reduce time span to 100 seconds 
                   % for better visualization

% Signal's angular frequency (different from sample
% frequency)
omegas = 2*pi*0.05;  % Set angular frequency to 
                     % 0.1 Hz (1 cycle per 10 seconds)
zeta = sin(omegas*tspan + rand(1,1)*2*pi);
                     % calculate the sine function
                     % with the random phase

% ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
figure;
% Time series plot
subplot(2,1,1);
plot(tspan, zeta, 'LineWidth',2);
title('Time Series of Narrow Band Process');
xlabel('Time  [s]');
ylabel('Amplitude');
set(gca,'FontName','times')
set(gca,'FontSize',18)
set(gca,'XAxisLocation','origin')
set(gca,'YAxisLocation','origin')
box off


% Autocorrelation
[acf, lags] = xcorr(zeta, 'coeff');

subplot(2,1,2);
plot(lags/fs, acf,  'LineWidth',2);
title('Autocorrelation Function');
xlabel('\tau [s]');
ylabel('Autocorrelation');
set(gca,'FontName','times')
set(gca,'FontSize',18)
set(gca,'XAxisLocation','origin')
set(gca,'YAxisLocation','origin')
box off
% vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv

```

