# main.py
import sys
import os
import numpy as np
import matplotlib.pyplot as plt

# Add internal package folder to Python path
sys.path.append(os.path.join(os.getcwd(), 'signal_ICT_ayush_subudhi_92400133138'))

# Import functions from modules
from unitary_signals import unit_step, unit_impulse, ramp_signal
from trigonometric_signals import sine_wave, cosine_wave
from operations import time_shift, signal_addition, signal_multiplication

# --------------------------
# 1. Generate Unit Step and Impulse Signals
# --------------------------
step = unit_step(20)
impulse = unit_impulse(20)

# --------------------------
# 2. Generate a Sine Wave
# --------------------------
t = np.linspace(0, 1, 1000)  # time vector from 0 to 1 sec
sine = sine_wave(2, 5, 0, t)  # amplitude=2, freq=5Hz, phase=0

# --------------------------
# 3. Time Shift the Sine Wave
# --------------------------
shifted_sine = time_shift(sine, 5)  # shift by +5 units

# --------------------------
# 4. Addition of Unit Step and Ramp
# --------------------------
ramp = ramp_signal(20)
added_signal = signal_addition(step, ramp)

# --------------------------
# 5. Multiply Sine and Cosine Waves
# --------------------------
cosine = cosine_wave(2, 5, 0, t)
multiplied_signal = signal_multiplication(sine, cosine)

# --------------------------
# Finished
# --------------------------
print("All signals generated and operations performed successfully.")
