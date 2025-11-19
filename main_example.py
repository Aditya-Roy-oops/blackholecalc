"""
Example usage of the BlackholeCalc library.
"""
from blackholecalc import event_horizon, hawking_radiation, accretion_disk
from blackholecalc.constants import SOLAR_MASS

def analyze_black_hole(mass_solar_units, spin, name="Unknown Object"):
    print(f"\n--- Analyzing: {name} ---")
    
    # Convert solar masses to kg
    mass_kg = mass_solar_units * SOLAR_MASS
    
    # 1. Calculate Event Horizon
    # If spin is 0, it uses Schwarzschild metric; if > 0, it uses Kerr metric.
    try:
        radius = event_horizon(mass=mass_kg, spin_param=spin)
        print(f"1. Event Horizon Radius: {radius/1000:,.2f} km")
    except ValueError as e:
        print(f"Error calculating radius: {e}")

    # 2. Calculate Hawking Temperature
    temp = hawking_radiation(mass_kg)
    print(f"2. Hawking Temperature:  {temp:.4e} Kelvin")

    # 3. Calculate Accretion Disk Luminosity (assuming active feeding)
    # We assume a standard accretion rate for this example
    try:
        luminosity = accretion_disk(mass=mass_kg, radius=radius, efficiency=0.1)
        print(f"3. Accretion Luminosity: {luminosity:.4e} Watts")
    except ValueError as e:
        print(f"Error calculating luminosity: {e}")

if __name__ == "__main__":
    # Example 1: Cygnus X-1 (Stellar Mass, High Spin)
    analyze_black_hole(mass_solar_units=21.2, spin=0.9, name="Cygnus X-1")

    # Example 2: Sagittarius A* (Supermassive, Moderate Spin)
    analyze_black_hole(mass_solar_units=4.1e6, spin=0.5, name="Sagittarius A*")