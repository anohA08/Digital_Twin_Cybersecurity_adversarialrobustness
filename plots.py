import os
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

plt.rcParams.update({
    "font.size": 11,
    "axes.titlesize": 14,
    "axes.labelsize": 12,
    "legend.fontsize": 10,
    
})

os.makedirs("results", exist_ok=True) 

def plot_soc(results):
    """
    Plot Battery State of Charge (SOC) over time.
    """
    plt.figure(figsize=(10, 5))

    plt.plot(
        results["Hour"],
        results["SOC"],
        marker="o",
        linewidth=2,
        label="Battery SOC"
    )

    plt.axhline(20, linestyle="--", color="red", label="Minimum SOC")
    plt.axhline(100, linestyle="--", color="green", label="Maximum SOC")

    plt.legend()
    plt.title("Battery State of Charge")
    plt.xlabel("Hour")
    plt.ylabel("SOC (%)")
    plt.grid(True,alpha=0.3)

    plt.savefig(
    "results/figures/soc_plot.png",
    dpi=300,
    bbox_inches="tight"
)
    plt.xticks(results["Hour"])
    plt.tight_layout()
    plt.show()
    plt.close()


def plot_energy(results):
    """
    Plot stored battery energy.
    """
    plt.figure(figsize=(8,4.5))

    plt.plot(
        results["Hour"],
        results["Energy"],
        marker="s",
        linewidth=2,
        label="Stored Energy"
    )

    plt.legend()
    plt.title("Battery Energy")
    plt.xlabel("Hour")
    plt.ylabel("Energy (kWh)")
    plt.grid(True,alpha=0.3)

    plt.savefig(
    "results/figures/energy_plot.png",
    dpi=300,
    bbox_inches="tight"
)
    plt.xticks(results["Hour"])
    plt.tight_layout()
    plt.show()
    plt.close()


def plot_solar_demand(results):
    """
    Plot solar generation and load demand.
    """
    plt.figure(figsize=(8,4.5))

    plt.plot(
        results["Hour"],
        results["Solar"],
        marker="o",
        linewidth=2,
        label="Solar"
    )

    plt.plot(
        results["Hour"],
        results["Demand"],
        marker="s",
        linewidth=2,
        label="Demand"
    )

    plt.title("Solar Generation vs Load Demand")
    plt.xlabel("Hour")
    plt.ylabel("Power (kW)")
    plt.legend()
    plt.grid(True,alpha=0.3)

    plt.xticks(results["Hour"])
    plt.savefig(
    "results/figures/solar_demand_plot.png",
    dpi=300,
    bbox_inches="tight"
)
    plt.tight_layout()
    plt.show()
    plt.close()


def plot_battery_power(results):
    """
    Plot charging/discharging power.
    """
    plt.figure(figsize=(10, 5))

    colors = [
        "green" if p >= 0 else "red"
        for p in results["Battery Power"]
    ]

    plt.bar(
        results["Hour"],
        results["Battery Power"],
        color=colors
    )
    
    plt.title("Battery Power")
    plt.xlabel("Hour")
    plt.ylabel("Power (kW)")
    plt.grid(True,alpha=0.3)

    plt.savefig("results/figures/battery_power_plot.png", dpi=300, bbox_inches="tight")
    plt.tight_layout()
    plt.show()
    plt.close()


def plot_sync_error(results):
    """
    Plot Digital Twin synchronization error over time.
    """
    plt.figure(figsize=(8,4.5))

    plt.plot(
        results["Hour"],
        results["Sync_Error"],
        marker="o",
        linewidth=2
    )
    plt.axhline(
            5,
            color="red",
            linestyle="--",
            label="Detection Threshold"
        )
    plt.legend()

    plt.title("Digital Twin Synchronization Error")
    plt.xlabel("Hour")
    plt.ylabel("SOC Error (%)")
    plt.grid(True,alpha=0.3)

    plt.xticks(results["Hour"])
    plt.savefig(
    "results/figures/sync_error_plot.png",
    dpi=300,
    bbox_inches="tight"
)
    plt.xticks(results["Hour"])
    plt.tight_layout()
    plt.show()
    plt.close()
    
def plot_attack(results):
    """
    Plot synchronization error highlighting attacks.
    """

    colors = [
        "red" if attack else "blue"
        for attack in results["Attack"]
    ]

    plt.figure(figsize=(8,4.5))

    plt.scatter(
        results["Hour"],
        results["Sync_Error"],
        c=colors,
        s=80
    )

    legend = [
        Line2D(
            [0], [0],
            marker="o",
            color="w",
            markerfacecolor="blue",
            label="Normal",
            markersize=8
        ),
        Line2D(
            [0], [0],
            marker="o",
            color="w",
            markerfacecolor="red",
            label="Spoofing Attack",
            markersize=8
        ),
    ]

    plt.legend(handles=legend)
    plt.xlabel("Hour")
    plt.ylabel("Synchronization Error (%)")
    plt.title("Synchronization Error During Sensor Spoofing Attack")
    plt.grid(True,alpha=0.3)

    plt.xticks(results["Hour"])
    plt.savefig("results/figures/attack_plot.png", dpi=300, bbox_inches="tight")
    plt.tight_layout()
    plt.show()
    plt.close()


def plot_detector_performance(results):
    """
    Compare actual attacks with detector performance.
    """
    actual_spoof = results["Attack"].sum()
    actual_replay = results["Replay Attack"].sum()

    basic_detected = results["Attack_Detected"].sum()
    advanced_detected = results["Advanced_Attack_Detected"].sum()

    labels = [
        "Spoofing\nAttacks",
        "Replay\nAttacks",
        "Basic\nDetector",
        "Advanced\nDetector"
    ]

    values = [
        actual_spoof,
        actual_replay,
        basic_detected,
        advanced_detected
    ]

    plt.figure(figsize=(8,4.5))
    
    colors = [
        "orange",
        "red",
        "steelblue",
        "green"
    ]

    plt.bar(
        labels,
        values,
        color=colors
    )

    

    plt.legend()       
    plt.title("Detector Performance Comparison")
    plt.ylabel("Number of Events")

    for i, v in enumerate(values):
        plt.text(i, v + 0.2, str(v), ha="center")

    plt.grid(axis="y", alpha=0.3)
    plt.savefig("results/figures/detector_performance.png", dpi=300, bbox_inches="tight")

    plt.tight_layout()
    plt.show()
    plt.close()