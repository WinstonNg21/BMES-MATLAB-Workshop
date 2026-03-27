%% Biomedical Engineering MATLAB Workshop
% Topic: Action Potential Visualization
% Name:
% Date:

clc; clear; close all;

%% =========================
%% PART 1: Time Vector
%% =========================

% TODO: Create a time vector from 0 to 10 ms
t = [];

%% =========================
%% PART 2: Resting Membrane Potential
%% =========================

% Typical resting potential ~ -70 mV

% TODO: Create a constant resting potential signal
Vm = [];

% TODO: Plot resting potential
figure;
plot(t, Vm);
title('Resting Membrane Potential');
xlabel('Time (ms)');
ylabel('Membrane Voltage (mV)');

%% =========================
%% PART 3: Depolarization Phase
%% =========================

% Depolarization rises to about +30 mV

% TODO: Modify Vm to include a rapid rise
% Hint: use logical indexing (t > a & t < b)

% Plot updated signal
figure;
plot(t, Vm);
title('Depolarization Phase');
xlabel('Time (ms)');
ylabel('Membrane Voltage (mV)');

%% =========================
%% PART 4: Repolarization Phase
%% =========================

% Voltage falls back toward -70 mV

% TODO: Add repolarization phase to Vm

figure;
plot(t, Vm);
title('Repolarization Phase');
xlabel('Time (ms)');
ylabel('Membrane Voltage (mV)');

%% =========================
%% PART 5: Hyperpolarization
%% =========================

% Undershoot below resting (~ -80 mV)

% TODO: Add hyperpolarization dip

figure;
plot(t, Vm);
title('Hyperpolarization');
xlabel('Time (ms)');
ylabel('Membrane Voltage (mV)');

%% =========================
%% PART 6: Full Action Potential Graph
%% =========================

% TODO: Combine all phases into one smooth signal

figure;
plot(t, Vm, 'LineWidth', 2);
grid on;

title('Action Potential');
xlabel('Time (ms)');
ylabel('Membrane Voltage (mV)');

%% =========================
%% PART 7: Annotate Key Phases
%% =========================

% TODO: Add labels using text() for:
% - Resting
% - Depolarization
% - Repolarization
% - Hyperpolarization

% Example:
% text(x, y, 'Label');

%% =========================
%% PART 8: Threshold Line
%% =========================

% Threshold ~ -55 mV

% TODO: Add horizontal threshold line
% Hint: yline()

figure;
plot(t, Vm, 'LineWidth', 2); hold on;
% yline(...)

title('Action Potential with Threshold');
xlabel('Time (ms)');
ylabel('Membrane Voltage (mV)');
legend('Membrane Potential','Threshold');

%% =========================
%% PART 9: Multiple Action Potentials
%% =========================

% TODO: Create repeated spikes (simulate neuron firing)

Vm_multi = [];

figure;
plot(t, Vm_multi);
title('Repeated Action Potentials');
xlabel('Time (ms)');
ylabel('Membrane Voltage (mV)');

%% =========================
%% PART 10: Challenge Section
%% =========================

% Choose one:
% 1. Change spike frequency
% 2. Add random noise to Vm
% 3. Measure spike amplitude
% 4. Detect peaks automatically

% Your code here: