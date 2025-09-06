# operations.py
import numpy as np
import matplotlib.pyplot as plt

def time_shift(signal, k):
    """
    Shifts the signal by k units.
    Positive k shifts to the right, negative k shifts to the left.
    """
    shifted = np.roll(signal, k)
    plt.stem(range(len(shifted)))  # signal plotted below
    plt.stem(range(len(shifted)), shifted)
    plt.title(f"Time Shifted Signal by {k} units")
    plt.show()
    return shifted

def time_scale(signal, k):
    """
    Scales the time axis of the signal by factor k.
    """
    indices = np.arange(0, len(signal), k)
    scaled = signal[indices.astype(int)]
    plt.stem(range(len(scaled)), scaled)
    plt.title(f"Time Scaled Signal by factor {k}")
    plt.show()
    return scaled

def signal_addition(signal1, signal2):
    """
    Adds two signals point-wise.
    If signals have different lengths, the addition is performed up to the shorter length.
    """
    length = min(len(signal1), len(signal2))
    added = signal1[:length] + signal2[:length]
    plt.stem(range(length), added)
    plt.title("Signal Addition")
    plt.show()
    return added

def signal_multiplication(signal1, signal2):
    """
    Multiplies two signals point-wise.
    If signals have different lengths, multiplication is performed up to the shorter length.
    """
    length = min(len(signal1), len(signal2))
    multiplied = signal1[:length] * signal2[:length]  # ✅ fixed ty*
