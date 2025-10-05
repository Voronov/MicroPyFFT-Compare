import cmath

def simple_fft(x):
    N = len(x)
    if N <= 1:
        return x
    even = simple_fft(x[0::2])
    odd = simple_fft(x[1::2])
    T = [cmath.exp(-2j * cmath.pi * k / N) * odd[k] for k in range(N // 2)]
    return [even[k] + T[k] for k in range(N // 2)] + \
           [even[k] - T[k] for k in range(N // 2)]
