import matplotlib.pyplot as plt

# ==================== PART A: Individual Cases ====================
def get_regime(M):  #Regime evaluation function
    """Return flight regime based on Mach number."""
    if M < 0.8:
        return "Subsonic"
    elif M <= 1.2:
        return "Transonic"
    elif M < 5.0:
        return "Supersonic"
    else:
        return "Hypersonic"

a = 340.0  # speed of sound in m/s

# Case 1
V = 250.0
M = V / a
print(f"Case 1: M = {M:.3f} | Regime = {get_regime(M)}")

# Case 2
V = 150.0
M = V / a
print(f"Case 2: M = {M:.3f} | Regime = {get_regime(M)}")



print("\n" + "="*50 + "\n")

# ==================== PART B: Velocity & Speed of Sound Lists ====================
V_values = [150, 370, 385, 2100, 15000]
a_values = [340.0, 400, 775, 1500, 2000]  # speed of sound for each velocity
M_values = []

print("Part B Results:") #Calculating  mach for each set of variables
for i in range(len(V_values)):
    V_val = V_values[i]
    a_val = a_values[i]
    M = V_val / a_val
    M_values.append(M)
    regime = get_regime(M)
    print(f"V = {V_val:.1f} m/s | a = {a_val:.1f} m/s | Mach = {M:.3f} | Regime = {regime}")

print("\nList of Mach numbers:", [round(m, 3) for m in M_values])

# ==================== PLOT 1: Mach vs Velocity ====================
plt.figure(figsize=(8, 6))
plt.plot(M_values, V_values, 'b-o', linewidth=2, markersize=8)
plt.xlabel('Mach Number (M)')
plt.ylabel('Velocity (m/s)')
plt.title('Mach vs Velocity')
plt.grid(True)
plt.show()

# ==================== PLOT 2: Mach vs Speed of Sound ====================
plt.figure(figsize=(8, 6))
plt.plot(M_values, a_values, 'r-s', linewidth=2, markersize=8)
plt.xlabel('Mach Number (M)')
plt.ylabel('Speed of Sound (m/s)')
plt.title('Mach vs Speed of Sound')
plt.grid(True)
plt.show()

# ==================== Atmosphere Plots ====================
altitudes = [0, 2000, 4000, 6000, 8000, 10000]
temps = []
pressure = []

for h in altitudes:
    T = 288.15 - 0.0065 * h
    temps.append(T)
    p = 101325 * ((1 - 2.25577e-5 * h) ** 5.25588)
    pressure.append(p)

# Plot Temperature vs Altitude
plt.figure(figsize=(8, 6))
plt.plot(temps, altitudes, 'b-o', linewidth=2, markersize=8)
plt.xlabel('Temperature (K)')
plt.ylabel('Altitude (m)')
plt.title('Temperature vs Altitude')
plt.grid(True)
plt.gca().invert_yaxis()
plt.show()

# Plot Pressure vs Altitude
plt.figure(figsize=(8, 6))
plt.plot(pressure, altitudes, 'r-s', linewidth=2, markersize=8)
plt.xlabel('Pressure (Pa)')
plt.ylabel('Altitude (m)')
plt.title('Pressure vs Altitude')
plt.grid(True)
plt.gca().invert_yaxis()
plt.show()