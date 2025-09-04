import numpy as np
import matplotlib.pyplot as plt

# Number of points to randomly generate
num_points = 100000  # Use an integer, no commas!

# Generate random points
x = np.random.rand(num_points)
y = np.random.rand(num_points)

# Calculate distance from the origin
distance_from_origin = np.sqrt(x**2 + y**2)

# Count points inside the circle
inside_circle = distance_from_origin <= 1
points_inside_circle = np.sum(inside_circle)

# Calculate pi
pi_estimate = 4 * (points_inside_circle / num_points)

print("Pi estimate:", pi_estimate)

# Plot points
plt.figure(figsize=(10, 10))
plt.scatter(x, y, s=1, color='blue', label="Outside Circle")  # Blue points outside the circle
plt.scatter(x[inside_circle], y[inside_circle], s=1, color='red', label="Inside Circle")  # Red points inside the circle
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Monte Carlo Simulation for Pi Estimation")
plt.legend()
plt.show()
