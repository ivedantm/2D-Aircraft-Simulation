import numpy as np

# ===============================
# PHYSICAL CONSTANTS
# ===============================

g = 9.81  # gravity (m/s^2)
rho0 = 1.225  # reference air density at sea level (kg/m^3)

# ===============================
# AERODYNAMIC COEFFICIENTS
# ===============================

DEFAULT_CL = 1.0   # default lift coefficient
DEFAULT_CD = 0.05  # default drag coefficient

# ===============================
# FUNCTIONS
# ===============================

def air_density(altitude):
    """
    Calculate air density as a function of altitude using
    a simple exponential model.
    """
    return rho0 * np.exp(-altitude / 8000)


def lift_force(speed, wing_area, cl=DEFAULT_CL, altitude=0):
    """
    Calculate lift force using the standard lift formula:
        L = 0.5 * rho * V^2 * S * C_L
    where:
    - rho is air density (depends on altitude)
    - V is speed
    - S is wing reference area
    - C_L is lift coefficient
    """
    rho = air_density(altitude)
    return 0.5 * rho * speed**2 * wing_area * cl


def drag_force(speed, wing_area, cd=DEFAULT_CD, altitude=0):
    """
    Calculate drag force using the drag equation:
        D = 0.5 * rho * V^2 * S * C_D
    where:
    - cd is the drag coefficient
    """
    rho = air_density(altitude)
    return 0.5 * rho * speed**2 * wing_area * cd


def weight_force(mass):
    """
    Weight force is simply mass * gravity downward.
    """
    return mass * g
