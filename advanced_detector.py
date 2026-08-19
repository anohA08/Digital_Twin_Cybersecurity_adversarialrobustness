class AdvancedAttackDetector:

    def __init__(
        self,
        spoof_threshold=15,
        sync_threshold=5,
        replay_limit=3,
        error_threshold=None,
        consecutive_limit=None,
    ):
        self.spoof_threshold = spoof_threshold

        # Support both naming schemes for compatibility with simulation instantiation
        self.sync_threshold = (
            error_threshold if error_threshold is not None else sync_threshold
        )
        self.error_threshold = self.sync_threshold

        self.replay_limit = (
            consecutive_limit if consecutive_limit is not None else replay_limit
        )
        self.consecutive_limit = self.replay_limit

        self.previous_soc = None
        self.sync_counter = 0
        self.error_counter = 0

        self.attack_detected = False
        self.attack_type = "None"

        self.total_measurements = 0
        self.total_detections = 0

    def detect(self, measured_soc, sync_error, delay_steps):
        self.total_measurements += 1

        # ----------------------------
        # First measurement
        # ----------------------------
        if self.previous_soc is None:
            self.previous_soc = measured_soc
            self.attack_detected = False
            self.attack_type = "None"
            return

        # Reset detector state
        self.attack_detected = False
        self.attack_type = "None"

        # ----------------------------
        # Rule 1 : Spoofing Detection
        # ----------------------------
        soc_change = abs(measured_soc - self.previous_soc)

        if soc_change > self.spoof_threshold:
            self.attack_detected = True
            self.attack_type = "Spoofing"

        # ----------------------------
        # Rule 2 : Replay Detection
        # ----------------------------
        else:
            if sync_error > self.sync_threshold:
                self.sync_counter += 1
            else:
                self.sync_counter = 0

            if self.sync_counter >= self.replay_limit:
                self.attack_detected = True
                self.attack_type = "Replay"

            # ----------------------------
            # Rule 3 : Delay Detection
            # ----------------------------
            elif delay_steps > 0 and sync_error > self.sync_threshold:
                self.attack_detected = True
                self.attack_type = "Delay"

        # Count only ONE detection per timestep
        if self.attack_detected:
            self.total_detections += 1

        # Store current value for next timestep
        self.previous_soc = measured_soc

    def statistics(self):
        return {
            "Measurements": self.total_measurements,
            "Detections": self.total_detections,
        }