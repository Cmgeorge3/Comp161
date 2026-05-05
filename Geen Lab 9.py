# -*- coding: utf-8 -*-
import matplotlib.pyplot as plt
import numpy as np

# ==================== Helper Functions ====================
def get_regime(M):
    """Return flight regime based on Mach number."""
    if M < 0.8:
        return "Subsonic"
    elif M <= 1.2:
        return "Transonic"
    elif M < 5.0:
        return "Supersonic"
    else:
        return "Hypersonic"

def temperature_isa(altitude):
    """
    Calculate temperature using ISA model.
    Works with both single values and numpy arrays.
    altitude in meters, temperature in Kelvin.
    """
    altitude = np.asarray(altitude)
    T = np.zeros_like(altitude, dtype=float)
    
    # Troposphere (0-11 km): T = 288.15 - 0.0065 * h
    mask_tropo = altitude <= 11000
    T[mask_tropo] = 288.15 - 0.0065 * altitude[mask_tropo]
    
    # Tropopause (11-20 km): constant T = 216.65
    mask_tropo_pause = (altitude > 11000) & (altitude <= 20000)
    T[mask_tropo_pause] = 216.65
    
    # Lower stratosphere (20-32 km): slight increase
    mask_strato = altitude > 20000
    T[mask_strato] = 216.65 + 0.001 * (altitude[mask_strato] - 20000)
    
    return T

def speed_of_sound_isa(altitude):
    """Calculate speed of sound using ISA temperature model."""
    gamma = 1.4  # ratio of specific heats for air
    R = 287.05   # specific gas constant for air (J/kg·K)
    T = temperature_isa(altitude)
    a = np.sqrt(gamma * R * T)
    return a

# ==================== PART A: Individual Cases ====================
print("="*50)
print("PART A: Individual Cases")
print("="*50)

a_ref = 340.0  # reference speed of sound at sea level (m/s)

# Case 1
V = 250.0
M = V / a_ref
print(f"Case 1: V = {V} m/s | a = {a_ref} m/s | M = {M:.3f} | Regime = {get_regime(M)}")

# Case 2
V = 150.0
M = V / a_ref
print(f"Case 2: V = {V} m/s | a = {a_ref} m/s | M = {M:.3f} | Regime = {get_regime(M)}")

print("\n" + "="*50 + "\n")

# ==================== PART B: Using CALCULATED Speed of Sound ====================
print("PART B: Results (Using ISA Model at Sea Level)")
print("="*50)

V_values = [150, 370, 385, 2100, 15000]

# Calculate speed of sound at sea level using ISA model
altitude_for_part_b = 0  # Sea level
a_calculated = speed_of_sound_isa(altitude_for_part_b)

print(f"Using ISA model at {altitude_for_part_b} m altitude:")
print(f"Calculated speed of sound (a) = {a_calculated:.2f} m/s\n")

print("V (m/s)   | a (m/s)   | Mach   | Regime")
print("-" * 47)

M_values = []

for V_val in V_values:
    M = V_val / a_calculated
    M_values.append(M)
    regime = get_regime(M)
    print(f"{V_val:8.1f} | {a_calculated:8.2f} | {M:.3f} | {regime}")

print(f"\nMach numbers: {[round(m, 3) for m in M_values]}")
print("\nNOTE: All Mach numbers calculated using ISA sea level speed of sound.")

print("\n" + "="*50 + "\n")

# ==================== PART B ALTERNATIVE: Different Altitudes ====================
print("PART B EXTENDED: Same Velocities at Different Altitudes")
print("="*50)

# Test altitudes: Sea level, 5 km, 10 km, 11 km (tropopause)
test_altitudes = [0, 5000, 10000, 11000]
V_values = [150, 370, 385, 2100, 15000]

print("\nHow Mach number changes with altitude for the same velocities:\n")

for alt in test_altitudes:
    a_at_alt = speed_of_sound_isa(alt)
    print(f"\nAt {alt/1000:.0f} km altitude (a = {a_at_alt:.1f} m/s):")
    print(f"   {'V (m/s)':>8} | {'Mach':>8} | {'Regime':>12}")
    print(f"   {'-'*35}")
    
    for V_val in V_values:
        M = V_val / a_at_alt
        regime = get_regime(M)
        print(f"   {V_val:8.1f} | {M:8.3f} | {regime:>12}")
    
    print()  # Empty line between altitudes

print("\n" + "="*50 + "\n")

# ==================== ATMOSPHERIC MODEL PLOTS ====================
# Generate altitude array (0 to 20,000m)
altitudes = np.arange(0, 20001, 100)  # 0 to 20km in 100m steps

# Calculate atmospheric properties
temps = temperature_isa(altitudes)
sos = speed_of_sound_isa(altitudes)

# Two constant velocities for Mach calculations
V_const1 = 250.0   # m/s (subsonic aircraft)
V_const2 = 500.0   # m/s (supersonic aircraft)

# Calculate Mach numbers using CALCULATED speed of sound
M_const1 = V_const1 / sos
M_const2 = V_const2 / sos

# Find where each velocity becomes supersonic (M >= 1)
def find_supersonic_altitude(V, altitudes, sos):
    """Find altitude where velocity becomes supersonic (M >= 1)"""
    M_vals = V / sos
    indices = np.where(M_vals >= 1.0)[0]
    if len(indices) > 0:
        idx = indices[0]
        return altitudes[idx], M_vals[idx]
    return None, None

# Find supersonic transition for both velocities
alt_supersonic1, M_at_transition1 = find_supersonic_altitude(V_const1, altitudes, sos)
alt_supersonic2, M_at_transition2 = find_supersonic_altitude(V_const2, altitudes, sos)

# ==================== CREATE SUBPLOTS ====================
fig, axes = plt.subplots(1, 3, figsize=(15, 6))

# Plot 1: Temperature vs Altitude
ax1 = axes[0]
ax1.plot(temps, altitudes/1000, 'b-', linewidth=2)

# Add horizontal lines for atmospheric layers
ax1.axhline(y=11, color='red', linestyle='--', alpha=0.5, linewidth=1.5, label='Tropopause (11 km)')
ax1.axhline(y=20, color='orange', linestyle='--', alpha=0.5, linewidth=1.5, label='Stratosphere begins (20 km)')

# Add vertical line at 216.65 K (constant tropopause temperature)
ax1.axvline(x=216.65, color='gray', linestyle=':', alpha=0.5, linewidth=1, label='Min temp = 216.65 K')

# Annotate atmospheric layers
ax1.text(240, 5.5, 'TROPOSPHERE', fontsize=9, ha='center', alpha=0.6, 
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
ax1.text(225, 14, 'TROPOPAUSE', fontsize=9, ha='center', alpha=0.6,
         bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.5))
ax1.text(228, 17.5, 'LOWER\nSTRATOSPHERE', fontsize=8, ha='center', alpha=0.6,
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

ax1.set_xlabel('Temperature (K)', fontsize=12)
ax1.set_ylabel('Altitude (km)', fontsize=12)
ax1.set_title('Temperature vs Altitude\n(ISA Model)', fontsize=14)
ax1.grid(True, alpha=0.3)
ax1.legend(loc='upper right', fontsize=9)

# Plot 2: Speed of Sound vs Altitude
ax2 = axes[1]
ax2.plot(sos, altitudes/1000, 'r-', linewidth=2)
ax2.set_xlabel('Speed of Sound (m/s)', fontsize=12)
ax2.set_ylabel('Altitude (km)', fontsize=12)
ax2.set_title('Speed of Sound vs Altitude\n(Calculated from ISA Temperature)', fontsize=14)
ax2.grid(True, alpha=0.3)
ax2.axhline(y=11, color='red', linestyle='--', alpha=0.5, label='Tropopause (11 km)')
ax2.axhline(y=20, color='orange', linestyle='--', alpha=0.5)

# Add annotation for speed of sound variation
ax2.annotate(f'Sea level: {sos[0]:.0f} m/s', xy=(sos[0], 0), xytext=(sos[0]-20, 2),
             arrowprops=dict(arrowstyle='->', color='gray', lw=1),
             fontsize=8, alpha=0.7)

# Find index at tropopause (11 km)
tropopause_idx = np.argmin(np.abs(altitudes - 11000))
ax2.annotate(f'Tropopause: {sos[tropopause_idx]:.0f} m/s', 
             xy=(sos[tropopause_idx], 11), xytext=(sos[tropopause_idx]-20, 13),
             arrowprops=dict(arrowstyle='->', color='gray', lw=1),
             fontsize=8, alpha=0.7)

ax2.legend(loc='upper right', fontsize=9)

# Plot 3: Mach Number vs Altitude
ax3 = axes[2]
ax3.plot(M_const1, altitudes/1000, 'g-', linewidth=2, label=f'V = {V_const1} m/s (Airliner)')
ax3.plot(M_const2, altitudes/1000, 'm-', linewidth=2, label=f'V = {V_const2} m/s (Fighter Jet)')

# Mark where each becomes supersonic (M = 1)
if alt_supersonic1:
    ax3.plot(1, alt_supersonic1/1000, 'go', markersize=10, zorder=5)
    ax3.annotate(f'M=1 at {alt_supersonic1/1000:.1f} km', 
                 xy=(1, alt_supersonic1/1000), 
                 xytext=(1.2, alt_supersonic1/1000 - 2),
                 arrowprops=dict(arrowstyle='->', color='green', lw=1.5),
                 fontsize=9, color='green')

if alt_supersonic2:
    ax3.plot(1, alt_supersonic2/1000, 'mo', markersize=10, zorder=5)
    ax3.annotate(f'M=1 at {alt_supersonic2/1000:.1f} km', 
                 xy=(1, alt_supersonic2/1000), 
                 xytext=(1.2, alt_supersonic2/1000 + 1),
                 arrowprops=dict(arrowstyle='->', color='magenta', lw=1.5),
                 fontsize=9, color='magenta')

ax3.set_xlabel('Mach Number', fontsize=12)
ax3.set_ylabel('Altitude (km)', fontsize=12)
ax3.set_title('Mach Number vs Altitude\n(Using Calculated Speed of Sound)', fontsize=14)
ax3.grid(True, alpha=0.3)
ax3.invert_yaxis()
ax3.axvline(x=1.0, color='red', linestyle='--', alpha=0.7, linewidth=2, label='M = 1 (Sonic boundary)')
ax3.axhline(y=11, color='red', linestyle=':', alpha=0.5, linewidth=1)

# Add regime regions for Mach plot
ax3.axvspan(0, 0.8, alpha=0.1, color='blue', label='Subsonic')
ax3.axvspan(0.8, 1.2, alpha=0.1, color='green', label='Transonic')
ax3.axvspan(1.2, 5.0, alpha=0.1, color='orange', label='Supersonic')
ax3.axvspan(5.0, 10, alpha=0.1, color='red', label='Hypersonic')

ax3.legend(loc='upper left', fontsize=8)

plt.tight_layout()
plt.show()

# ==================== SUPERSONIC TRANSITION SUMMARY ====================
print("\n" + "="*50)
print("SUPERSONIC TRANSITION ANALYSIS")
print("="*50)

for V_test in [250, 340, 500, 1000, 1500]:
    alt_sup, M_at = find_supersonic_altitude(V_test, altitudes, sos)
    
    if alt_sup:
        regime = get_regime(M_at)
        print(f"V = {V_test:4.0f} m/s becomes supersonic at {alt_sup:.0f} m ({alt_sup/1000:.1f} km)")
        print(f"      └─ Mach = {M_at:.3f} at transition | Regime = {regime}")
    else:
        max_M = np.max(V_test / sos)
        print(f"V = {V_test:4.0f} m/s remains SUBSONIC throughout 0-20 km altitude (max M = {max_M:.3f})")

# ==================== ADDITIONAL INFO ====================
print("\n" + "="*50)
print("ATMOSPHERIC MODEL NOTES")
print("="*50)
print(f"Sea level temperature: {temperature_isa(0):.2f} K")
print(f"Sea level speed of sound: {speed_of_sound_isa(0):.2f} m/s")
print(f"Tropopause (11 km) temperature: {temperature_isa(11000):.2f} K")
print(f"Tropopause (11 km) speed of sound: {speed_of_sound_isa(11000):.2f} m/s")
print(f"20 km temperature: {temperature_isa(20000):.2f} K")
print(f"20 km speed of sound: {speed_of_sound_isa(20000):.2f} m/s")
print("\n" + "="*50)