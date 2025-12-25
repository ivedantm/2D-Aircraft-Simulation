import numpy as np
from physics import air_density, weight_force, lift_force, drag_force

def run_simulation(aircraft, dt=0.1, cruise_altitude=1000, landing_altitude=0, max_time=300):
    """
    Simulate a simple controlled flight:
    1) Takeoff
    2) Climb to cruise_altitude
    3) Cruise
    4) Descent and landing
    """

    # Unpack aircraft data
    empty_mass = aircraft["empty_weight"]
    mtow = aircraft["max_takeoff_weight"]
    engines = aircraft["engine_count"]
    thrust_per_engine = aircraft["max_thrust_per_engine"]
    
    # Mass stays constant (simple model)
    mass = mtow

    # Estimate wing reference area from weight (simple approximation)
    wing_area = empty_mass * 0.08

    # Initial position & velocity
    t = 0.0
    x, y = 0.0, 0.0
    vx, vy = 0.0, 0.0

    # Target climb rate
    climb_rate = 5.0  # m/s vertical climb

    # Flight phase: -1 means on ground, 0 climb, 1 cruise, 2 descent
    phase = -1

    # Data histories for plotting
    time_history = []
    x_history = []
    y_history = []
    vx_history = []
    vy_history = []

    while t < max_time:
        
        rho = air_density(y)
        thrust = engines * thrust_per_engine

        # phase transitions
        if phase == -1:  # ground / takeoff
            # thrust accelerates forward
            vx += (thrust/mass) * dt
            # check if lift now > weight for takeoff
            lift = lift_force(vx, wing_area, altitude=y)
            if lift > weight_force(mass):
                phase = 0  # begin climb
                vy = climb_rate

        elif phase == 0:  # climb
            # maintain vertical velocity for climb phase
            vy = climb_rate
            if y >= cruise_altitude:
                phase = 1

        elif phase == 1:  # cruise
            vy = 0  # level flight
            if t > max_time * 0.7:  # begin descent near end
                phase = 2

        elif phase == 2:  # descent
            vy = -climb_rate
            if y <= landing_altitude:
                vy = 0
                y = 0
                break  # landed

        speed = np.sqrt(vx**2 + vy**2)

        # compute aerodynamic forces
        lift = lift_force(speed, wing_area, altitude=y)
        drag = drag_force(speed, wing_area, altitude=y)

        # force components
        fx_thrust = thrust
        fy_thrust = 0.0

        fx_drag = -drag * (vx / (speed + 1e-6))
        fy_drag = -drag * (vy / (speed + 1e-6))

        fy_weight = -weight_force(mass)
        
        # net forces
        fx_total = fx_thrust + fx_drag
        fy_total = fy_thrust + fy_drag + fy_weight + lift

        ax = fx_total / mass
        ay = fy_total / mass

        vx += ax * dt
        vy += ay * dt

        x += vx * dt
        y += vy * dt

        # enforce ground constraint
        if y < 0:
            y = 0
            vy = 0

        time_history.append(t)
        x_history.append(x)
        y_history.append(y)
        vx_history.append(vx)
        vy_history.append(vy)

        t += dt

    return {
        "time": time_history,
        "x": x_history,
        "y": y_history,
        "vx": vx_history,
        "vy": vy_history
    }
