# =====================================
# Battery Configuration
# =====================================

BATTERY_CAPACITY = 100          # kWh
INITIAL_SOC = 50                # %
MIN_SOC = 20                    # %
MAX_SOC = 100                   # %

CHARGE_EFFICIENCY = 0.95
DISCHARGE_EFFICIENCY = 0.95

MAX_CHARGE_POWER = 20           # kW
MAX_DISCHARGE_POWER = 20        # kW

TIME_STEP = 1                   # hour

# =====================================
# Communication Delay
# =====================================

DELAY_STEPS = 2

# =====================================
# Sensor Configuration
# =====================================

SENSOR_NOISE_STD = 0.5          # % SOC

# =====================================
# Sensor Spoofing Attack
# =====================================

SPOOF_ATTACK_PROBABILITY = 0.20
SPOOF_AMOUNT = 20               # % SOC

# =====================================
# Replay Attack
# =====================================

REPLAY_ATTACK_PROBABILITY = 0.15
REPLAY_LENGTH = 5

# =====================================
# Basic Detector
# =====================================

BASIC_DETECTION_THRESHOLD = 15

# =====================================
# Advanced Detector
# =====================================

ADVANCED_SYNC_THRESHOLD = 5
ADVANCED_REPLAY_LIMIT = 3