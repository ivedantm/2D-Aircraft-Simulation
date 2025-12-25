import matplotlib.pyplot as plt

def plot_trajectory(sim_data, aircraft):
    """
    Plot the trajectory of the flight: altitude vs horizontal distance.
    """
    plt.figure(figsize=(10, 6))
    plt.plot(sim_data["x"], sim_data["y"])
    plt.title(f"Flight Trajectory: {aircraft['model']}")
    plt.xlabel("Horizontal Distance (m)")
    plt.ylabel("Altitude (m)")
    plt.grid(True)
    plt.show()


def plot_speed(sim_data, aircraft):
    """
    Plot speed vs time for the flight.
    """
    speed = [ (vx**2 + vy**2)**0.5 for vx, vy in zip(sim_data["vx"], sim_data["vy"]) ]

    plt.figure(figsize=(10, 6))
    plt.plot(sim_data["time"], speed)
    plt.title(f"Speed vs Time: {aircraft['model']}")
    plt.xlabel("Time (s)")
    plt.ylabel("Speed (m/s)")
    plt.grid(True)
    plt.show()