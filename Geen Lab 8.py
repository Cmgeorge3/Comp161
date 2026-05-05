# -*- coding: utf-8 -*-
import matplotlib.pyplot as plt

# Data
V = [150, 250, 300, 400, 500]  # velocity List
a = [340.0, 400, 775, 1500, 2000]  # speed of sound for each velocity
M_values = []

# Calculate Mach numbers
for i in range(len(V)):
    M = V[i] / a[i]  # Mach number for each velocity using corresponding a value
    M_values.append(M)

# Plot Mach vs Velocity (x = M, y = V)
plt.figure(figsize=(8, 6))
plt.plot(M_values, V, 'b-o')
plt.xlabel('Mach Number (M)')
plt.ylabel('Velocity (m/s)')  # Fixed: was plt.label()
plt.title('Mach vs Velocity')
plt.grid(True)
plt.gca().invert_yaxis()  # Put ground at bottom
plt.show()

print("List of Mach numbers: ")
print(M_values)

# Plot Mach vs Speed of Sound (x = M_values, y = a)
plt.figure(figsize=(8, 6))
plt.plot(M_values, a, 'b-o')
plt.xlabel('Mach Number')  # Fixed: only one xlabel
plt.ylabel('Speed of Sound (m/s)')  # Fixed: was second xlabel
plt.title('Mach vs Speed of Sound')
plt.grid(True)
plt.gca().invert_yaxis()  # Put ground at bottom
plt.show()

#Model 1 is better because the scaling of the graph indicate it is more accurate, the shape is notably similar and considering the formula these graphs may be the same
#