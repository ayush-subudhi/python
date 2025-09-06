import numpy as np
import matplotlib.pyplot as plt

def unit_step(n):
    signal = np.ones(n)
    plt.stem(range(n), signal)  # Removed use_line_collection
    plt.title("Unit Step Signal")
    plt.show()
    return signal

def unit_impulse(n):
    signal = np.zeros(n)
    signal[0] = 1
    plt.stem(range(n), signal)  # Removed use_line_collection
    plt.title("Unit Impulse Signal")
    plt.show()
    return signal

def ramp_signal(n):
    signal = np.arange(n)
    plt.stem(range(n), signal)  # Removed use_line_collection
    plt.title("Ramp Signal")
    plt.show()
    return signal
