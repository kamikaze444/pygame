import numpy as np
import matplotlib.pyplot as plt

# Stereographic projection from 3D to 2D
def stereographic_projection_3d_to_2d(point):
    x, y, z = point
    # Apply the stereographic projection formula
    return np.array([x / (1 - z), y / (1 - z)])

# Generate points on a unit sphere in 3D (for example purposes)
def generate_sphere_points(num_points=1000):
    # Random spherical coordinates
    phi = np.random.uniform(0, 2 * np.pi, num_points)
    theta = np.random.uniform(0, np.pi, num_points)
    
    # Convert spherical to Cartesian coordinates
    x = np.sin(theta) * np.cos(phi)
    y = np.sin(theta) * np.sin(phi)
    z = np.cos(theta)
    
    return np.vstack((x, y, z)).T

# Generate some points on the surface of a sphere
points_3d = generate_sphere_points()

# Apply stereographic projection to all 3D points
projected_points_2d = np.array([stereographic_projection_3d_to_2d(p) for p in points_3d])

# Plot the result in 2D
plt.scatter(projected_points_2d[:, 0], projected_points_2d[:, 1], s=1)
plt.title('Stereographic Projection from 3D to 2D')
plt.xlabel('x\'')
plt.ylabel('y\'')
plt.gca().set_aspect('equal', adjustable='box')
plt.show()