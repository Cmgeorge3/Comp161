 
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
    
H = [0, 2000, 4000, 6000, 8000]
T = [288.15, 275.15, 262.15, 249.15, 236.15]

V_values = [150, 250, 300, 400, 500]
a = 340 

for V in V_values:
    M = V / a
    print(f"M = {M:.3f} | Regime = {get_regime(M)}")


# 1. Mean temperature
mean_temp = sum(T) / len(T)
print(f"1. Mean Temperature: {mean_temp:.2f} K")

# 2. Temperature drop from sea level to 8000 m
delta_T = T[-1] - T[0]  # T at 8000m - T at 0m
print(f"2. Temperature Drop (0 to 8000 m): {delta_T:.2f} K")

# 3. Temperature at 4000 m
t_4000 = T[2]  # Index 2 corresponds to 4000 m
print(f"3. Temperature at 4000 m: {t_4000:.2f} K")

M = V / a
print(f"Case 2: M = {M:.3f} | Regime = {get_regime(M)}")

#The temperature profile suggests that temperature decreases at a constant rate of 6.5 K per 1,000 meters of altitude gain.
#The arrays used represent the output of an atmosphere model and serve as input to downstream calculations (Mach number, engine performance, etc.).
#The Mach array decouples the two systems, the Evaluator doesn't need to know the velocity or speed of sound; it only needs the Mach number to make its classification.
#One function call processes many points instead of looping and calling a function repeatedly
#and passing the full dataset preserves the complete profile, making it easier to debug and trace how outputs relate to inputs

#Yes I used AI.
#It Identified syntax errors, Clarified concepts, and logic errors
