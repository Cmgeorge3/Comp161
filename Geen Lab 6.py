import matplotlib.pyplot as plt

# Data
altitudes = [0, 2000, 4000, 6000, 8000, 10000]
temps = []
pressure = []

# Calculate values
for h in altitudes:
    T = 288.15 - 0.0065 * h
    temps.append(T)
    
    p = 101325 * ((1 - 2.25577 * 10**-5 * h)**5.25588)
    pressure.append(p)

# Plot Temperature vs Altitude (x = temp, y = altitude)
plt.figure(figsize=(8, 6))
plt.plot(temps, altitudes, 'b-o')
plt.xlabel('Temperature (K)')
plt.ylabel('Altitude (m)')
plt.title('Temperature vs Altitude')
plt.grid(True)
plt.gca().invert_yaxis()  # Put ground at bottom
plt.show()

# Plot Pressure vs Altitude (x = pressure, y = altitude)
plt.figure(figsize=(8, 6))
plt.plot(pressure, altitudes, 'r-o')
plt.xlabel('Pressure (Pa)')
plt.ylabel('Altitude (m)')
plt.title('Pressure vs Altitude')
plt.grid(True)
plt.gca().invert_yaxis()  # Put ground at bottom
plt.show()


# Temperature decreases as altitude increases
# Pressure decreases as altitude increases
# Trends like this are important in engineering because these are crucial 
# factors/details that definetly affect project such as the flight evaluation system
