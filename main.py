import pandas as pd
import config

from battery import Battery
from utils import load_data
from simulation import Simulation
from logger import logger
from digital_twin import DigitalTwin

pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)
pd.set_option("display.max_colwidth", None)

from plots import (
    plot_soc,
    plot_energy,
    plot_solar_demand,
    plot_battery_power,
    plot_sync_error,
    plot_attack,
    plot_detector_performance,
)

# ------------------------------------
# Create Batteries
# ------------------------------------

physical_battery = Battery(
    capacity=config.BATTERY_CAPACITY,
    initial_soc=config.INITIAL_SOC,
    min_soc=config.MIN_SOC,
    max_soc=config.MAX_SOC,
    charge_efficiency=config.CHARGE_EFFICIENCY,
    discharge_efficiency=config.DISCHARGE_EFFICIENCY,
)

twin_battery = Battery(
    capacity=config.BATTERY_CAPACITY,
    initial_soc=config.INITIAL_SOC,
    min_soc=config.MIN_SOC,
    max_soc=config.MAX_SOC,
    charge_efficiency=config.CHARGE_EFFICIENCY,
    discharge_efficiency=config.DISCHARGE_EFFICIENCY,
)

digital_twin = DigitalTwin(twin_battery)

# ------------------------------------
# Load Dataset
# ------------------------------------

data = load_data("Bess_data.csv")

# ------------------------------------
# Run Simulation
# ------------------------------------

simulation = Simulation(
    physical_battery,
    digital_twin,
    data,
)

results = simulation.run()

# ------------------------------------
# Basic Statistics
# ------------------------------------

print()
print(results.describe())

maximum_soc = results["SOC"].max()
minimum_soc = results["SOC"].min()

maximum_energy = results["Energy"].max()
minimum_energy = results["Energy"].min()

print("\nMaximum SOC:", maximum_soc)
print("Minimum SOC:", minimum_soc)

print("\nMaximum Energy:", maximum_energy)
print("Minimum Energy:", minimum_energy)

# ------------------------------------
# Detector Statistics
# ------------------------------------

print("\n========== Basic Detector Statistics ==========")
print(simulation.detector.statistics())

print("\n========== Advanced Detector Statistics ==========")
print(simulation.advanced_detector.statistics())

# ------------------------------------
# Evaluation Metrics
# ------------------------------------

stats = simulation.evaluation.statistics()

print("\n========== Evaluation Metrics ==========")

for key, value in stats.items():
    if isinstance(value, float):
        print(f"{key}: {value:.3f}")
    else:
        print(f"{key}: {value}")

# ------------------------------------
# Overall Evaluation
# ------------------------------------

print("\n========== Overall Evaluation ==========")

print("Total Simulation Steps :", len(results))
print("Spoofing Attacks       :", results["Attack"].sum())
print("Replay Attacks         :", results["Replay Attack"].sum())
print("Basic Detector Alerts  :", results["Attack_Detected"].sum())
print("Advanced Detector Alerts:", results["Advanced_Attack_Detected"].sum())

print("\n========== Detector Results ==========\n")

print(results[
    [
        "Hour",
        "SOC",
        "Spoofed_SOC",
        "Replay_SOC",
        "Replay Attack",
        "Attack_Detected",
        "Advanced_Attack_Detected",
        "Advanced_Attack_Type",
    ]
])

# ------------------------------------
# Detection Rate
# ------------------------------------

total_attacks = (
    results["Attack"].sum()
    + results["Replay Attack"].sum()
)

advanced_detected = results["Advanced_Attack_Detected"].sum()

if total_attacks > 0:
    detection_rate = (
        advanced_detected / total_attacks
    ) * 100
else:
    detection_rate = 0

false_alarms = len(
    results[
        (results["Advanced_Attack_Detected"] == True)
        &
        (results["Attack"] == False)
        &
        (results["Replay Attack"] == False)
    ]
)

print(f"\nDetection Rate : {detection_rate:.2f}%")
print("False Alarms  :", false_alarms)

# ------------------------------------
# Save Validation Report
# ------------------------------------

with open("results/validation_report.txt", "w") as file:

    file.write("BESS Validation Report\n")
    file.write("----------------------\n")

    file.write(f"Maximum SOC : {maximum_soc:.2f}\n")
    file.write(f"Minimum SOC : {minimum_soc:.2f}\n")
    file.write(f"Maximum Energy : {maximum_energy:.2f}\n")
    file.write(f"Minimum Energy : {minimum_energy:.2f}\n")

    file.write("\nCybersecurity Evaluation\n")
    file.write("------------------------\n")
    file.write(f"Simulation Steps: {len(results)}\n")
    file.write(f"Spoofing Attacks: {results['Attack'].sum()}\n")
    file.write(f"Replay Attacks: {results['Replay Attack'].sum()}\n")
    file.write(f"Advanced Detections: {advanced_detected}\n")
    file.write(f"Detection Rate: {detection_rate:.2f}%\n")
    file.write(f"False Alarms: {false_alarms}\n")

    file.write("\nEvaluation Metrics\n")
    file.write("------------------\n")

    for key, value in stats.items():
        if isinstance(value, float):
            file.write(f"{key}: {value:.3f}\n")
        else:
            file.write(f"{key}: {value}\n")

# ------------------------------------
# Save CSV
# ------------------------------------

results.to_csv(
    "results/simulation_results.csv",
    index=False,
)

# ------------------------------------
# Full Results
# ------------------------------------

print(results)

# ------------------------------------
# Plots
# ------------------------------------

plot_soc(results)
plot_energy(results)
plot_solar_demand(results)
plot_battery_power(results)
plot_sync_error(results)
plot_attack(results)
plot_detector_performance(results)

logger.info("Simulation completed successfully.")

# ------------------------------------
# Validation Checks
# ------------------------------------

print(
    "SOC Valid:",
    (results["SOC"].min() >= 20)
    and
    (results["SOC"].max() <= 100),
)

print(
    "Energy Valid:",
    (results["Energy"].min() >= 0)
    and
    (results["Energy"].max() <= config.BATTERY_CAPACITY),
)

print("\n========================================")
print("Simulation completed successfully.")
print("Results saved in the results folder.")
print("========================================")