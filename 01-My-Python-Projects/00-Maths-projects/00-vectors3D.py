# =====================================================
# VECTOR EXPERIMENT WITH FULL VISUALIZATION
# Google Colab - Python
# =====================================================

# 1. IMPORT LIBRARIES
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from mpl_toolkits.mplot3d import Axes3D

# =====================================================
# 2. CREATE VECTORS
# =====================================================

A = np.array([3, 4, 2])
B = np.array([2, 1, 3])

print("=" * 50)
print(" VECTOR EXPERIMENT")
print("=" * 50)

print("\nVector A =", A)
print("Vector B =", B)

# =====================================================
# 3. VECTOR OPERATIONS
# =====================================================

addition = A + B
subtraction = A - B
dot_product = np.dot(A, B)
cross_product = np.cross(A, B)

magnitude_A = np.linalg.norm(A)
magnitude_B = np.linalg.norm(B)

# Angle between vectors
cos_theta = dot_product / (magnitude_A * magnitude_B)
angle = np.degrees(np.arccos(np.clip(cos_theta, -1, 1)))

# Unit vectors
unit_A = A / magnitude_A
unit_B = B / magnitude_B

# =====================================================
# 4. DISPLAY RESULTS
# =====================================================

print("\n========== RESULTS ==========")

print("\nAddition (A+B):", addition)
print("Subtraction (A-B):", subtraction)

print("\nDot Product:", dot_product)
print("Cross Product:", cross_product)

print("\nMagnitude A:", round(magnitude_A, 3))
print("Magnitude B:", round(magnitude_B, 3))

print("\nAngle between A and B:",
      round(angle, 2), "degrees")

print("\nUnit Vector A:", np.round(unit_A, 3))
print("Unit Vector B:", np.round(unit_B, 3))

# =====================================================
# 5. 2D VECTOR VISUALIZATION
# =====================================================

fig, ax = plt.subplots(figsize=(8, 7))

A2 = A[:2]
B2 = B[:2]
C2 = A2 + B2

ax.quiver(0, 0, A2[0], A2[1],
          angles='xy', scale_units='xy',
          scale=1, color='blue',
          label='Vector A')

ax.quiver(0, 0, B2[0], B2[1],
          angles='xy', scale_units='xy',
          scale=1, color='red',
          label='Vector B')

ax.quiver(0, 0, C2[0], C2[1],
          angles='xy', scale_units='xy',
          scale=1, color='green',
          label='A + B')

ax.set_xlim(-1, 7)
ax.set_ylim(-1, 7)
ax.axhline(0, color='black')
ax.axvline(0, color='black')
ax.grid(True)

ax.set_xlabel("X Axis")
ax.set_ylabel("Y Axis")
ax.set_title("2D Vector Visualization")
ax.legend()

plt.show()

# =====================================================
# 6. 3D VECTOR VISUALIZATION
# =====================================================

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

vectors = [
    (A, 'Vector A', 'blue'),
    (B, 'Vector B', 'red'),
    (addition, 'A + B', 'green'),
    (cross_product, 'A x B', 'purple')
]

for v, name, color in vectors:

    ax.quiver(
        0, 0, 0,
        v[0], v[1], v[2],
        color=color,
        label=name,
        arrow_length_ratio=0.12,
        linewidth=2
    )

ax.set_xlabel("X Axis")
ax.set_ylabel("Y Axis")
ax.set_zlabel("Z Axis")

ax.set_title("3D Vector Visualization")
ax.legend()

plt.show()

# =====================================================
# 7. INTERACTIVE 3D VISUALIZATION - PLOTLY
# =====================================================

fig = go.Figure()

interactive_vectors = [
    (A, "Vector A", "blue"),
    (B, "Vector B", "red"),
    (addition, "A + B", "green"),
    (cross_product, "A x B", "purple")
]

for v, name, color in interactive_vectors:

    fig.add_trace(go.Scatter3d(
        x=[0, v[0]],
        y=[0, v[1]],
        z=[0, v[2]],
        mode='lines+markers+text',
        name=name,
        line=dict(color=color, width=7),
        marker=dict(size=4),
        text=["", name],
        textposition="top center"
    ))

fig.update_layout(
    title="Interactive 3D Vector Experiment",
    scene=dict(
        xaxis_title="X Axis",
        yaxis_title="Y Axis",
        zaxis_title="Z Axis",
        aspectmode="data"
    ),
    width=900,
    height=700
)

fig.show()

# =====================================================
# 8. VECTOR MAGNITUDE COMPARISON
# =====================================================

names = ['Vector A', 'Vector B']
values = [magnitude_A, magnitude_B]

plt.figure(figsize=(7, 5))
plt.bar(names, values, color=['blue', 'red'])

plt.title("Vector Magnitude Comparison")
plt.ylabel("Magnitude")
plt.grid(axis='y', alpha=0.3)

plt.show()

# =====================================================
# 9. FINAL SUMMARY
# =====================================================

print("\n========== FINAL SUMMARY ==========")

print("Vector Addition:", addition)
print("Vector Subtraction:", subtraction)
print("Dot Product:", dot_product)
print("Cross Product:", cross_product)
print("Angle:", round(angle, 2), "degrees")

print("\nAll Vector Experiments Completed Successfully!")

