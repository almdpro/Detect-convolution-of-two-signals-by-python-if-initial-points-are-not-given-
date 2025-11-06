import numpy as np
import matplotlib.pyplot as plt

x = [1,2]
y = [1,2,4]


# Convolution
conv_xy = np.convolve(x, y, mode='full')

# Time indices
time_x = np.arange(len(x))
time_y = np.arange(len(y))
time_conv_xx = np.arange(-len(x) + 1, len(x))
time_conv_xy = np.arange(-len(y) + 1, len(x))



# Original signals
plt.subplot(3, 1, 1)
plt.stem(time_x, x, linefmt='b-', markerfmt='bo', basefmt=' ', label='Stem')
plt.plot(time_x, x, 'r--o', alpha=0.7, label='Line')
plt.title('Signal x')
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.legend()
plt.grid(True)

plt.subplot(3, 1, 2)
plt.stem(time_y, y, linefmt='g-', markerfmt='go', basefmt=' ', label='Stem')
plt.plot(time_y, y, 'm--o', alpha=0.7, label='Line')
plt.title('Signal y')
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.legend()
plt.grid(True)


# Cross-convolution
plt.subplot(3, 1, 3)
plt.stem(time_conv_xy, conv_xy, linefmt='m-', markerfmt='mo', basefmt=' ', label='Stem')
plt.plot(time_conv_xy, conv_xy, 'g--o', alpha=0.7, label='Line')
plt.title('Cross-convolution x*y')
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()

# Print values
print("Signal x:", x)
print("Signal h:", y)
print("Cross-convolution x*h:", conv_xy)