import math


class ECMBattery:
    """
    First-order Thevenin Equivalent Circuit Model (ECM)
    for a Battery Energy Storage System.

    States:
        SOC : State of Charge (0-100%)
        Vp  : Polarization voltage (V)

    Outputs:
        OCV : Open-circuit voltage (V)
        Vt  : Terminal voltage (V)
    """

    def __init__(
        self,
        capacity_ah,
        initial_soc,
        nominal_voltage=3.7,
        r0=0.01,
        r1=0.015,
        c1=2000.0,
        min_soc=20.0,
        max_soc=100.0,
    ):

        if capacity_ah <= 0:
            raise ValueError("Battery capacity must be positive.")

        if not 0 <= initial_soc <= 100:
            raise ValueError(
                "Initial SOC must be between 0 and 100%."
            )

        if r0 <= 0 or r1 <= 0 or c1 <= 0:
            raise ValueError(
                "ECM parameters R0, R1 and C1 must be positive."
            )

        self.capacity_ah = capacity_ah
        self.soc = initial_soc

        self.nominal_voltage = nominal_voltage

        # ECM parameters
        self.r0 = r0
        self.r1 = r1
        self.c1 = c1

        # SOC limits
        self.min_soc = min_soc
        self.max_soc = max_soc

        # Polarization voltage
        self.vp = 0.0

        # Initial electrical states
        self.current = 0.0
        self.ocv = self.calculate_ocv()
        self.terminal_voltage = self.ocv

    # --------------------------------------------------
    # OCV-SOC relationship
    # --------------------------------------------------

    def calculate_ocv(self):
        """
        Calculate open-circuit voltage from SOC.

        SOC is converted from percentage to a normalized
        value between 0 and 1.
        """

        soc_normalized = self.soc / 100.0

        # Simple initial OCV-SOC approximation
        return 3.0 + 1.2 * soc_normalized

    # --------------------------------------------------
    # State update
    # --------------------------------------------------

    def update(self, current, timestep):
        """
        Update SOC, polarization voltage and terminal voltage.

        Convention:
            current > 0  : discharge
            current < 0  : charge
        """

        if timestep <= 0:
            raise ValueError("Timestep must be positive.")

        self.current = current

        # ----------------------------------------------
        # 1. SOC update
        # ----------------------------------------------

        delta_soc = (
            current * timestep
            / self.capacity_ah
        ) * 100.0

        self.soc -= delta_soc

        # Apply SOC limits
        self.soc = max(
            self.min_soc,
            min(self.soc, self.max_soc)
        )

        # ----------------------------------------------
        # 2. Polarization voltage update
        # ----------------------------------------------

        tau = self.r1 * self.c1

        alpha = math.exp(
            -timestep / tau
        )

        self.vp = (
            alpha * self.vp
            +
            self.r1
            * (1 - alpha)
            * current
        )

        # ----------------------------------------------
        # 3. OCV update
        # ----------------------------------------------

        self.ocv = self.calculate_ocv()

        # ----------------------------------------------
        # 4. Terminal voltage
        # ----------------------------------------------

        self.terminal_voltage = (
            self.ocv
            - self.vp
            - current * self.r0
        )

        return self.terminal_voltage

    # --------------------------------------------------
    # Getters
    # --------------------------------------------------

    def get_soc(self):
        return self.soc

    def get_ocv(self):
        return self.ocv

    def get_terminal_voltage(self):
        return self.terminal_voltage

    def get_polarization_voltage(self):
        return self.vp

    def reset(self, initial_soc):
        """
        Reset the ECM state.
        """

        if not 0 <= initial_soc <= 100:
            raise ValueError(
                "Initial SOC must be between 0 and 100%."
            )

        self.soc = initial_soc
        self.vp = 0.0
        self.current = 0.0

        self.ocv = self.calculate_ocv()
        self.terminal_voltage = self.ocv