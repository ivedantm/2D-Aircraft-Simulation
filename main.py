import csv
from simulation import run_simulation
from visualize import plot_trajectory, plot_speed

def load_aircraft_data(csv_file="aircraft_data.csv"):
    aircraft_list = []
    with open(csv_file, encoding="utf8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            aircraft_list.append({
                "aircraft_id": row["aircraft_id"],
                "model": row["model"],
                "manufacturer": row["manufacturer"],
                "empty_weight": float(row["empty_weight_kg"]),
                "max_takeoff_weight": float(row["max_takeoff_weight_kg"]),
                "engine_count": int(row["engine_count"]),
                "max_thrust_per_engine": float(row["max_thrust_per_engine_N"]),
                "cruise_speed": float(row["cruise_speed_mps"])
            })
    return aircraft_list


def main():
    aircraft_list = load_aircraft_data()
    print("Loaded aircraft:")
    for i, ac in enumerate(aircraft_list):
        print(f"{i}: {ac['model']} ({ac['manufacturer']})")

    choice = int(input("Choose aircraft index to simulate: "))
    aircraft = aircraft_list[choice]

    print(f"Simulating flight for: {aircraft['model']}")

    sim_data = run_simulation(aircraft)

    plot_trajectory(sim_data, aircraft)
    plot_speed(sim_data, aircraft)


if __name__ == "__main__":
    main()