import pandas as pd
import config

import os

os.makedirs("results/figures", exist_ok=True)
os.makedirs("results/data", exist_ok=True)
os.makedirs("results/reports", exist_ok=True)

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
data = load_data("results/data/Bess_data.csv")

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
# Experiment Summary
# ------------------------------------

maximum_soc = results["SOC"].max()
minimum_soc = results["SOC"].min()

maximum_energy = results["Energy"].max()
minimum_energy = results["Energy"].min()

stats = simulation.evaluation.statistics()

spoofing_attacks = results["Attack"].sum()
replay_attacks = results["Replay Attack"].sum()
total_attacks = spoofing_attacks + replay_attacks

basic_alerts = results["Attack_Detected"].sum()
advanced_alerts = results["Advanced_Attack_Detected"].sum()

print("\n" + "=" * 65)
print("        BESS DIGITAL TWIN CYBERSECURITY EXPERIMENT")
print("=" * 65)

print("\nBattery Statistics")
print("-" * 65)
print(f"Maximum SOC               : {maximum_soc:.2f}%")
print(f"Minimum SOC               : {minimum_soc:.2f}%")
print(f"Maximum Energy            : {maximum_energy:.2f} kWh")
print(f"Minimum Energy            : {minimum_energy:.2f} kWh")

print("\nAttack Summary")
print("-" * 65)
print(f"Simulation Steps          : {len(results)}")
print(f"Spoofing Attacks          : {spoofing_attacks}")
print(f"Replay Attacks            : {replay_attacks}")
print(f"Total Attacks             : {total_attacks}")

print("\nDetector Summary")
print("-" * 65)
print(f"Basic Detector Alerts     : {basic_alerts}")
print(f"Advanced Detector Alerts  : {advanced_alerts}")

print("\n========== Physics Validation ==========")
print(simulation.physics_validator.statistics())

print("\nPerformance Metrics")
print("-" * 65)

for key, value in stats.items():
    if isinstance(value, float):
        print(f"{key:<28}: {value:.3f}")
    else:
        print(f"{key:<28}: {value}")

print("=" * 65)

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

print("\nAdditional Metrics")
print("-" * 65)
print(f"Detection Rate          : {detection_rate:.2f}%")
print(f"False Alarms            : {false_alarms}")
print("=" * 65)

# ------------------------------------
# Save Validation Report
# ------------------------------------

with open(
    "results/reports/validation_report.txt",
    "w"
) as file:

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
    "results/data/simulation_results.csv",
    index=False,
)

# ------------------------------------
# Full Results
# ------------------------------------

#print(results)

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