# International Standard Atmosphere (ISA) Model

A Python implementation of the International Standard Atmosphere (ISA) model from sea level to 86 km altitude. This model calculates temperature, pressure, density, and speed of sound for aerospace engineering applications.

## Features

- ✅ Complete ISA model from 0-86 km altitude
- ✅ 7 atmospheric layers with piecewise temperature lapse rates
- ✅ Computes: Temperature, Pressure, Density, Speed of Sound
- ✅ Command-line interface with unit conversion (m, km, ft, kft)
- ✅ Python module for programmatic use
- ✅ Validation against standard ISA tables
- ✅ No external dependencies (pure Python)

## Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/isa-atmosphere.git
cd isa-atmosphere

# Make the CLI executable (optional)
chmod +x isa_atmosphere.py
Usage
Command Line Interface
bash
# Show validation table
./isa_atmosphere.py

# Get properties at specific altitude
./isa_atmosphere.py 11000            # 11 km in meters
./isa_atmosphere.py 11 km            # 11 kilometers
./isa_atmosphere.py 36000 ft         # 36,000 feet
./isa_atmosphere.py 36 kft           # 36 kfeet

# Range of altitudes
./isa_atmosphere.py --range 0 20 2 km  # 0 to 20 km, step 2 km

# Run validation tests
./isa_atmosphere.py --validate

# Show help
./isa_atmosphere.py --help
Python Module
python
from isa import isa_atmosphere, altitude_from_pressure, true_airspeed

# Get atmospheric properties
altitude = 11000  # meters
atm = isa_atmosphere(altitude)

print(f"Temperature: {atm['temperature']:.2f} K")
print(f"Pressure: {atm['pressure']:.1f} Pa")
print(f"Density: {atm['density']:.6f} kg/m³")
print(f"Speed of sound: {atm['speed_of_sound']:.2f} m/s")

# Calculate true airspeed
mach = 0.85
tas = true_airspeed(mach, altitude)
print(f"True airspeed at Mach {mach}: {tas:.1f} m/s")

# Find altitude from pressure
pressure = 22632.0  # Pa (pressure at 11 km)
alt = altitude_from_pressure(pressure)
print(f"Altitude for {pressure} Pa: {alt:.1f} m")
Atmospheric Layers
The model implements the standard ISA layers:

Layer	Altitude Range (km)	Lapse Rate (K/km)	Description
Troposphere	0-11	-6.5	Temperature decreases with altitude
Tropopause	11-20	0	Isothermal layer
Stratosphere 1	20-32	+1.0	Temperature increases (ozone heating)
Stratosphere 2	32-47	+2.8	Continued temperature increase
Stratopause	47-51	0	Isothermal layer
Mesosphere 1	51-71	-2.8	Temperature decreases
Mesosphere 2	71-86	-2.0	Continued temperature decrease
Validation
The model is validated against standard ISA reference values:

Altitude (km)	Temperature (K)	Pressure (kPa)	Density (kg/m³)	Speed of Sound (m/s)
0	288.15	101.325	1.2250	340.29
11	216.65	22.632	0.3639	295.07
20	216.65	5.4749	0.0880	295.07
32	228.65	0.8680	0.0132	303.09
47	270.65	0.1109	0.0014	329.80
Applications
Aircraft performance analysis

Flight trajectory simulation

Aerodynamic calculations

Propulsion system performance

Aerospace vehicle design

Atmospheric research

Flight simulator development

File Structure
text
isa-atmosphere/
├── isa_atmosphere.py     # Main CLI executable
├── isa.py               # Python module for importing
├── test_isa.py          # Unit tests
├── examples/            # Usage examples
│   └── basic_usage.py
├── requirements.txt     # Python dependencies
├── LICENSE             # MIT License
└── README.md           # This file
Running Tests
bash
# Run unit tests
python3 test_isa.py

# Run validation
./isa_atmosphere.py --validate
Dependencies
Python 3.7+

No external libraries required

License
This project is licensed under the MIT License - see the LICENSE file for details.

Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

Fork the repository

Create your feature branch (git checkout -b feature/amazing-feature)

Commit your changes (git commit -m 'Add some amazing feature')

Push to the branch (git push origin feature/amazing-feature)

Open a Pull Request

References
ICAO Standard Atmosphere (Doc 7488/3)

US Standard Atmosphere (1976)

ISO 2533:1975 Standard Atmosphere
