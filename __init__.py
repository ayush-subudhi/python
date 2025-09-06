# __init__.py

from .unitary_signals import unit_step, unit_impulse, ramp_signal
from .trigonometric_signals import sine_wave, cosine_wave, exponential_signal
from .operations import time_shift, time_scale, signal_addition, signal_multiplication

__all__ = [
    'unit_step', 'unit_impulse', 'ramp_signal',
    'sine_wave', 'cosine_wave', 'exponential_signal',
    'time_shift', 'time_scale', 'signal_addition', 'signal_multiplication'
]
import numpy as np
import matplotlib.pyplot as plt

def unit_step(n):
    """Generate a unit step signal of length n."""
    signal = np.ones(n)
    plt.figure()
    plt.stem(range(n), signal, use_line_collection=True)
    plt.title("Unit Step Signal")
    plt.xlabel("n")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.show()
    return signal

def unit_impulse(n):
    """Generate a unit impulse signal of length n."""
    signal = np.zeros(n)
    signal[0] = 1
    plt.figure()
    plt.stem(range(n), signal, use_line_collection=True)
    plt.title("Unit Impulse Signal")
    plt.xlabel("n")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.show()
    return signal

def ramp_signal(n):
    """Generate a ramp signal of length n."""
    signal = np.arange(n)
    plt.figure()
    plt.stem(range(n), signal, use_line_collection=True)
    plt.title("Ramp Signal")
    plt.xlabel("n")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.show()
    return signal
  
