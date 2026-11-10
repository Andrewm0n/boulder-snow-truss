"""Every constant in the project: one place, SI units, with a source."""

# Location and data (Open-Meteo historical weather API, no key needed)
LATITUDE = 40.015          # Boulder, CO (deg)
LONGITUDE = -105.27        # (deg)
START_DATE = "2005-01-01"  # 20 years of history
END_DATE = "2024-12-31"

# Physics
G = 9.81                   # gravity (m/s^2)
SNOW_DENSITY = 200         # settled snow (kg/m^3), assumption, varied in uncertainty.py

# Roof geometry
SPAN = 8.0                 # truss length, wall to wall (m)
SPACING = 0.6              # distance between neighboring trusses (m)
WIDER_SPAN = 10.0          # S4 what-if: a wider roof (m)
HEIGHTS = [round(0.5 + 0.1 * i, 1) for i in range(46)]   # sweep 0.5 to 5.0 m

# Douglas Fir-Larch No.2 lumber, NDS Supplement Table 4A (psi converted to Pa)
FT = 3.96e6                # allowable tension stress, 575 psi (Pa)
FC = 9.31e6                # allowable compression stress, 1350 psi (Pa)
E_MIN = 4.00e9             # stiffness for buckling design, 580,000 psi (Pa)
WOOD_DENSITY = 545         # Douglas fir, Coast, 12% moisture (kg/m^3); USDA FPL Bulletin 208
MIN_SIDE = 0.038           # smallest member allowed, 1.5 in lumber thickness (m)

# Lumber price (fetch_price.py saves a live one; this is used if none is saved)
BOARD_FOOT = 0.0023597     # 1 ft x 1 ft x 1 in of lumber (m^3)
LUMBER_PRICE_FALLBACK = 0.516   # $ per board foot: CME lumber futures (mill price) on 2026-11-10
