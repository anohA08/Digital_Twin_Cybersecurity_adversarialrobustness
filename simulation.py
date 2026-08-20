import pandas as pd

import config
from sensor import Sensor
from delay import DelayBuffer
from attack import SensorSpoofingAttack
from detector import AttackDetector
from replay_attack import ReplayAttack
from advanced_detector import AdvancedAttackDetector
from evaluation import DetectorEvaluation
from physics_validator import PhysicsValidator


class Simulation:
    """
    Runs the complete BESS Digital Twin simulation,
    including cyber attacks and attack detection.
    """

    def __init__(self, battery, digital_twin, data):
        self.battery = battery
        self.digital_twin = digital_twin
        self.data = data

        self.results = []

        # Components
        self.sensor = Sensor()

        self.delay = DelayBuffer(
            delay_steps=config.DELAY_STEPS
        )

        self.attacker = SensorSpoofingAttack(
            attack_probability=0.20,
            spoof_amount=20,
        )

        self.replay_attack = ReplayAttack(
            probability=0.15,
            replay_length=5,
        )

        self.detector = AttackDetector(
            threshold=15
        )

        self.advanced_detector = AdvancedAttackDetector(
            error_threshold=5,
            consecutive_limit=3,
        )

        self.evaluation = DetectorEvaluation()

        self.physics_validator = PhysicsValidator()

    def run(self):

        for _, row in self.data.iterrows():

            # ------------------------------------
            # Read Dataset
            # ------------------------------------

            hour = row["Hour"]
            solar = row["Solar"]
            demand = row["Demand"]

            net_power = solar - demand

            # ------------------------------------
            # Battery Operation
            # ------------------------------------

            if net_power > 0:

                charge_power = min(
                    net_power,
                    config.MAX_CHARGE_POWER,
                )

                self.battery.charge(
                    charge_power,
                    config.TIME_STEP,
                )

                battery_power = charge_power

            elif net_power < 0:

                discharge_power = min(
                    abs(net_power),
                    config.MAX_DISCHARGE_POWER,
                )

                self.battery.discharge(
                    discharge_power,
                    config.TIME_STEP,
                )

                battery_power = -discharge_power

            else:

                battery_power = 0

            # ------------------------------------
            # Sensor Measurement
            # ------------------------------------

            true_soc = self.battery.get_soc()

            measured_soc = self.sensor.measure_soc(
                true_soc
            )
            physics_result = self.physics_validator.validate(measured_soc)

            # ------------------------------------
            # Cyber Attack Simulation
            # ------------------------------------

            spoofed_soc, spoof_attack = self.attacker.attack(
                measured_soc
            )

            replayed_soc, replay_attack = self.replay_attack.attack(
                spoofed_soc
            )

            actual_attack = spoof_attack or replay_attack

            # ------------------------------------
            # Communication Delay
            # ------------------------------------

            delayed_soc = self.delay.update(
                replayed_soc
            )

            # ------------------------------------
            # Digital Twin Synchronization
            # ------------------------------------

            self.digital_twin.update(
                delayed_soc
            )

            sync_error = self.digital_twin.calculate_error(
                self.battery
            )

            # ------------------------------------
            # Basic Detector
            # ------------------------------------

            self.detector.detect(
                replayed_soc
            )

            attack_detected = self.detector.attack_detected

            # ------------------------------------
            # Advanced Detector
            # ------------------------------------

            self.advanced_detector.detect(
                replayed_soc,
                sync_error,
                self.delay.delay_steps,
            )

            advanced_attack_detected = (
                self.advanced_detector.attack_detected
            )

            advanced_attack_type = (
                self.advanced_detector.attack_type
            )

            # ------------------------------------
            # Performance Evaluation
            # ------------------------------------

            self.evaluation.update(
                actual_attack,
                advanced_attack_detected,
            )

            # ------------------------------------
            # Store Results
            # ------------------------------------

            self.results.append(
                {
                    "Hour": hour,
                    "Solar": solar,
                    "Demand": demand,
                    "Net Power": net_power,
                    "Battery Power": battery_power,
                    "Energy": self.battery.energy,
                    "SOC": true_soc,
                    "Sync_Error": sync_error,
                    "Delay Steps": self.delay.delay_steps,
                    "Attack": spoof_attack,
                    "Replay Attack": replay_attack,
                    "Spoofed_SOC": spoofed_soc,
                    "Replay_SOC": replayed_soc,
                    "Attack_Detected": attack_detected,
                    "Advanced_Attack_Detected": advanced_attack_detected,
                    "Advanced_Attack_Type": advanced_attack_type,
                    "Physics_Valid": physics_result["valid"],
                    "Physics_Violations": ", ".join(physics_result["violations"]),
                }
            )

        return pd.DataFrame(self.results)