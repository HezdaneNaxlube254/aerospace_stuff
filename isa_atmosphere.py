#!/usr/bin/env python3
"""
International Standard Atmosphere (ISA) Model - Executable Version
Computes temperature, pressure, density, and speed of sound from 0-86 km
Run: python3 isa_atmosphere.py or ./isa_atmosphere.py (after chmod +x)
"""

import math
import sys

# ================================================
# PHYSICAL CONSTANTS (SI UNITS)
# ================================================
G0 = 9.80665          # gravitational acceleration at sea level [m/s²]
R = 287.05287         # specific gas constant for dry air [J/(kg·K)]
GAMMA = 1.4           # ratio of specific heats for air
T0 = 288.15           # sea level temperature [K]
P0 = 101325.0         # sea level pressure [Pa]
RHO0 = P0 / (R * T0)  # sea level density [kg/m³]

# ================================================
# ATMOSPHERIC LAYER DEFINITIONS
# ================================================
LAYERS = [
    [0, -0.0065, T0, P0],          # Troposphere (0-11 km)
    [11000, 0.0, None, None],      # Tropopause (11-20 km)
    [20000, 0.001, None, None],    # Stratosphere 1 (20-32 km)
    [32000, 0.0028, None, None],   # Stratosphere 2 (32-47 km)
    [47000, 0.0, None, None],      # Stratopause (47-51 km)
    [51000, -0.0028, None, None],  # Mesosphere 1 (51-71 km)
    [71000, -0.002, None, None]    # Mesosphere 2 (71-86 km)
]

def compute_layer_base_values():
    """Initialize temperature and pressure at each layer base."""
    for i in range(1, len(LAYERS)):
        h_base_prev, L_prev, T_base_prev, P_base_prev = LAYERS[i-1]
        h_diff = LAYERS[i][0] - h_base_prev
        
        if abs(L_prev) < 1e-10:  # Isothermal layer
            T_boundary = T_base_prev
            P_boundary = P_base_prev * math.exp(-G0 * h_diff / (R * T_base_prev))
        else:  # Layer with temperature lapse
            T_boundary = T_base_prev + L_prev * h_diff
            exponent = -G0 / (R * L_prev)
            P_boundary = P_base_prev * (T_boundary / T_base_prev) ** exponent
        
        LAYERS[i][2] = T_boundary
        LAYERS[i][3] = P_boundary

compute_layer_base_values()

def isa_atmosphere(altitude):
    """
    Compute ISA atmospheric properties at given altitude.
    
    Args:
        altitude (float): Geometric altitude above sea level [m]
    
    Returns:
        dict: temperature (K), pressure (Pa), density (kg/m³), 
              speed_of_sound (m/s), layer (int)
    """
    altitude = max(0.0, min(altitude, 86000.0))
    
    # Find layer
    layer_idx = 0
    for i in range(len(LAYERS)-1, -1, -1):
        if altitude >= LAYERS[i][0]:
            layer_idx = i
            break
    
    h_base, L, T_base, P_base = LAYERS[layer_idx]
    delta_h = altitude - h_base
    temperature = T_base + L * delta_h
    
    # Compute pressure
    if abs(L) < 1e-10:  # Isothermal
        pressure = P_base * math.exp(-G0 * delta_h / (R * T_base))
    else:  # Polytropic
        exponent = -G0 / (R * L)
        pressure = P_base * (temperature / T_base) ** exponent
    
    density = pressure / (R * temperature)
    speed_of_sound = math.sqrt(GAMMA * R * temperature)
    
    return {
        'temperature': temperature,
        'pressure': pressure,
        'density': density,
        'speed_of_sound': speed_of_sound,
        'layer': layer_idx
    }

def print_isa_table():
    """Display ISA properties at key altitudes."""
    print("\n" + "="*80)
    print("INTERNATIONAL STANDARD ATMOSPHERE (ISA) - VALIDATION TABLE")
    print("="*80)
    print(f"{'Altitude':<12} {'Temperature':<14} {'Pressure':<16} {'Density':<16} {'Speed of Sound':<16}")
    print(f"{'(km)':<12} {'(K)':<14} {'(kPa)':<16} {'(kg/m³)':<16} {'(m/s)':<16}")
    print("-"*80)
    
    altitudes = [0, 11000, 20000, 32000, 47000, 51000, 71000, 86000]
    layer_names = ["Tropo", "TropoPause", "Strato1", "Strato2", 
                   "StratoPause", "Meso1", "Meso2"]
    
    for alt in altitudes:
        atm = isa_atmosphere(alt)
        print(f"{alt/1000:<12.1f} {atm['temperature']:<14.2f} "
              f"{atm['pressure']/1000:<16.3f} {atm['density']:<16.6f} "
              f"{atm['speed_of_sound']:<16.2f}  {layer_names[atm['layer']]}")
    
    print("="*80)

def print_usage():
    """Display command-line usage information."""
    print("\nISA Atmosphere Model - Command Line Interface")
    print("="*50)
    print("Usage:")
    print("  ./isa_atmosphere.py                    # Show validation table")
    print("  ./isa_atmosphere.py <altitude>         # Get properties at altitude (m)")
    print("  ./isa_atmosphere.py <alt> <unit>       # With unit (m, km, ft, kft)")
    print("  ./isa_atmosphere.py --range start end step  # Range of altitudes")
    print("\nExamples:")
    print("  ./isa_atmosphere.py 11000              # At 11 km (in meters)")
    print("  ./isa_atmosphere.py 11 km              # At 11 kilometers")
    print("  ./isa_atmosphere.py 36000 ft           # At 36,000 feet")
    print("  ./isa_atmosphere.py --range 0 11000 1000  # From 0 to 11 km, step 1 km")
    print("  ./isa_atmosphere.py --validate         # Run validation tests")
    print("="*50)

def convert_to_meters(value, unit):
    """Convert altitude from various units to meters."""
    unit = unit.lower()
    if unit in ['m', 'meter', 'meters']:
        return value
    elif unit in ['km', 'kilometer', 'kilometers']:
        return value * 1000
    elif unit in ['ft', 'feet', 'foot']:
        return value * 0.3048
    elif unit in ['kft', 'kfeet']:
        return value * 304.8
    else:
        raise ValueError(f"Unknown unit: {unit}")

def run_validation():
    """Run validation against known ISA values."""
    print("\n" + "="*60)
    print("VALIDATION TESTS")
    print("="*60)
    
    # Known reference values (altitude in m, T in K, P in Pa, ρ in kg/m³)
    reference = [
        (0, 288.15, 101325, 1.22500),
        (11000, 216.65, 22632, 0.36391),
        (20000, 216.65, 5474.9, 0.08803),
        (32000, 228.65, 868.02, 0.01322),
        (47000, 270.65, 110.91, 0.00143),
    ]
    
    print("\nComparison with Standard ISA Tables:")
    print(f"{'Alt (km)':<10} {'T (K)':<10} {'T ref':<10} {'Error %':<10} "
          f"{'P (kPa)':<12} {'P ref':<12} {'Error %':<10}")
    print("-"*70)
    
    all_ok = True
    for alt, T_ref, P_ref, rho_ref in reference:
        atm = isa_atmosphere(alt)
        T_err = abs(atm['temperature'] - T_ref) / T_ref * 100
        P_err = abs(atm['pressure'] - P_ref) / P_ref * 100
        rho_err = abs(atm['density'] - rho_ref) / rho_ref * 100
        
        status = "✓" if T_err < 0.1 and P_err < 0.1 else "✗"
        if status == "✗":
            all_ok = False
        
        print(f"{alt/1000:<10.1f} {atm['temperature']:<10.2f} {T_ref:<10.2f} {T_err:<10.3f}% "
              f"{atm['pressure']/1000:<12.3f} {P_ref/1000:<12.3f} {P_err:<10.3f}% {status}")
    
    print("\n" + "="*60)
    if all_ok:
        print("✓ All tests passed within 0.1% tolerance")
    else:
        print("✗ Some tests failed - check implementation")
    print("="*60)

def print_altitude_details(altitude_m):
    """Print detailed atmospheric properties at specified altitude."""
    atm = isa_atmosphere(altitude_m)
    layer_names = ["Troposphere (0-11 km)", "Tropopause (11-20 km)", 
                   "Stratosphere 1 (20-32 km)", "Stratosphere 2 (32-47 km)",
                   "Stratopause (47-51 km)", "Mesosphere 1 (51-71 km)", 
                   "Mesosphere 2 (71-86 km)"]
    
    print("\n" + "="*60)
    print(f"ATMOSPHERIC PROPERTIES AT {altitude_m:.0f} m ({altitude_m/1000:.2f} km)")
    print("="*60)
    print(f"Layer: {layer_names[atm['layer']]}")
    print(f"Temperature: {atm['temperature']:.2f} K ({atm['temperature']-273.15:.2f} °C)")
    print(f"Pressure: {atm['pressure']:.1f} Pa ({atm['pressure']/100:.2f} hPa)")
    print(f"Density: {atm['density']:.6f} kg/m³")
    print(f"Speed of sound: {atm['speed_of_sound']:.2f} m/s ({atm['speed_of_sound']*1.94384:.1f} knots)")
    
    # Derived quantities
    if altitude_m > 0:
        sl = isa_atmosphere(0)
        print(f"\nRelative to Sea Level:")
        print(f"  Density ratio (σ): {atm['density']/sl['density']:.4f}")
        print(f"  Pressure ratio (δ): {atm['pressure']/sl['pressure']:.4f}")
        print(f"  Temperature ratio (θ): {atm['temperature']/sl['temperature']:.4f}")
    
    # Flight performance examples
    print(f"\nFlight Performance (Examples):")
    print(f"  Mach 0.8: True Airspeed = {0.8*atm['speed_of_sound']:.1f} m/s "
          f"({0.8*atm['speed_of_sound']*1.94384:.0f} knots)")
    print(f"  Dynamic pressure at M0.8: {0.5*atm['density']*(0.8*atm['speed_of_sound'])**2/1000:.1f} kPa")
    print("="*60)

def main():
    """Main command-line interface."""
    if len(sys.argv) == 1:
        # No arguments - show validation table
        print_isa_table()
        run_validation()
        print("\nFor command-line usage: ./isa_atmosphere.py --help")
        return
    
    # Check for specific commands
    if sys.argv[1] in ['--help', '-h']:
        print_usage()
        return
    
    if sys.argv[1] in ['--validate', '-v']:
        run_validation()
        return
    
    if sys.argv[1] in ['--range', '-r']:
        # Range mode: --range start end step
        if len(sys.argv) < 5:
            print("Error: --range requires start, end, and step values")
            print_usage()
            return
        
        try:
            start = float(sys.argv[2])
            end = float(sys.argv[3])
            step = float(sys.argv[4])
            
            # Assume meters unless unit specified
            if len(sys.argv) > 5:
                unit = sys.argv[5]
                start = convert_to_meters(start, unit)
                end = convert_to_meters(end, unit)
                step = convert_to_meters(step, unit)
            
            print(f"\nAltitude Range: {start/1000:.1f} to {end/1000:.1f} km, step {step/1000:.1f} km")
            print("="*80)
            print(f"{'Altitude (km)':<15} {'Temp (K)':<12} {'Pressure (kPa)':<15} {'Density':<12} {'Speed (m/s)':<12}")
            print("-"*80)
            
            alt = start
            while alt <= end:
                atm = isa_atmosphere(alt)
                print(f"{alt/1000:<15.2f} {atm['temperature']:<12.2f} "
                      f"{atm['pressure']/1000:<15.3f} {atm['density']:<12.6f} "
                      f"{atm['speed_of_sound']:<12.2f}")
                alt += step
            print("="*80)
        except ValueError as e:
            print(f"Error: {e}")
            print_usage()
        return
    
    # Single altitude mode
    try:
        altitude = float(sys.argv[1])
        
        # Check for unit specification
        if len(sys.argv) > 2:
            unit = sys.argv[2]
            altitude = convert_to_meters(altitude, unit)
        
        print_altitude_details(altitude)
        
    except ValueError as e:
        print(f"Error: Invalid input - {e}")
        print_usage()
        sys.exit(1)

if __name__ == "__main__":
    main()
