import config


class PhysicsValidator:
    """
    Physics-Informed Validator for Battery Energy Storage System (BESS).

    This module checks whether the measured battery state violates
    known physical operating constraints.

    Current Version:
    ----------------
    ✓ SOC operating limits

    Future versions will include:
    - Maximum SOC change rate
    - Energy consistency
    - Charge/discharge consistency
    """

    def __init__(
        self,
        min_soc=config.MIN_SOC,
        max_soc=config.MAX_SOC,
    ):
        self.min_soc = min_soc
        self.max_soc = max_soc

        self.total_checks = 0
        self.total_violations = 0

    def validate(self, current_soc):
        """
        Validate battery SOC.

        Parameters
        ----------
        current_soc : float
            Current measured State of Charge.

        Returns
        -------
        dict
            {
                "valid": bool,
                "violations": list
            }
        """

        self.total_checks += 1

        violations = []

        # ----------------------------
        # Check 1: SOC Operating Limits
        # ----------------------------
        if current_soc < self.min_soc:
            violations.append("SOC below minimum limit")

        if current_soc > self.max_soc:
            violations.append("SOC above maximum limit")

        if violations:
            self.total_violations += 1

        return {
            "valid": len(violations) == 0,
            "violations": violations,
        }

    def statistics(self):
        """
        Return validator statistics.
        """

        return {
            "Total Checks": self.total_checks,
            "Total Violations": self.total_violations,
        }