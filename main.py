import time
import math
import urandom
import fft_bench
import cfft

N = 256
DEBUG = True


def debug(msg):
    if DEBUG:
        print("[DEBUG]", msg)

print("=" * 50)
print("Comparison of MicroPython and C-module")
print("Topic: Acceleration of computations using C extension")
print("=" * 50)
print()

# ---------------------------
# Generate Test Signal
# ---------------------------
debug("Generating test signal...")
signal = [
    math.sin(2 * math.pi * 5 * i / N) + (urandom.getrandbits(8) - 128) / 256
    for i in range(N)
]
debug(f"Signal created ({len(signal)} elements)")

# ---------------------------
# FFT with Python realization
# ---------------------------
print("\nPerforming FFT calculation (Python)...")
t0 = time.ticks_ms()
fft_result_py = fft_bench.simple_fft(signal)
t1 = time.ticks_ms()
time_py = time.ticks_diff(t1, t0)
debug(f"FFT (Python) completed in {time_py} ms")

# ---------------------------
# FFT with C module
# ---------------------------
print("Performing FFT calculation (C-module)...")
t0 = time.ticks_ms()
fft_result_c = cfft.fft(signal)
t1 = time.ticks_ms()
time_c = time.ticks_diff(t1, t0)
debug(f"FFT (C-module) completed in {time_c} ms")

# ---------------------------
# Check Results
# ---------------------------
print("Comparing results...")
diff_sum = 0
for i in range(min(len(fft_result_py), len(fft_result_c))):
    diff_sum += abs(fft_result_py[i] - fft_result_c[i])
diff_avg = diff_sum / N
debug(f"Average difference in results: {diff_avg:.6f}")

# ---------------------------
# Results Summary
# ---------------------------
print("\n" + "=" * 50)
print("{:^50}".format("RESULTS COMPARISON"))
print("=" * 50)
print(f"{'Method':<20}{'Time (ms)':<12}{'Acceleration':<12}")
print("-" * 50)
speedup = time_py / max(1, time_c)
print(f"{'Python FFT':<20}{time_py:<12}{'1x':<12}")
print(f"{'C FFT':<20}{time_c:<12}{f'{speedup:.1f}x':<12}")
print("=" * 50)
print(f"Average difference in results: {diff_avg:.6f}")
print("=" * 50)
print("Computation completed successfully ✅")
