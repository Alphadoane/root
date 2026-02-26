import numpy as np

class ProtectionModule:
    def __init__(self, rust_storage, logger):
        """
        Initialize the Cyber Protection module (Layer 5 of the Cognitive Architecture).
        """
        self.storage = rust_storage
        self.logger = logger
        self.last_hashes = []
        self.alert_threshold = 3  # Alert if more than 3 high-jitter frames
        self.consecutive_jitter_count = 0

    def verify_state(self, memory_key, expected_data):
        """
        Verifies the integrity of stored states using the Rust core.
        """
        if not self.storage:
            return True # Mock success if no storage
            
        try:
            # We verify the raw string representation for this stub
            is_valid = self.storage.verify_integrity(memory_key, expected_data)
            if not is_valid:
                if self.logger:
                    self.logger.log("CRITICAL", "protection", f"Integrity violation detected for key: {memory_key}")
                return False
            return True
        except Exception as e:
            if self.logger:
                self.logger.log("ERROR", "protection", f"State verification failed: {e}")
            return False

    def detect_adversarial_noise(self, feature_vector):
        """
        Simple detector for adversarial perturbations (high-frequency jitter).
        """
        # Calculate local variance as a proxy for 'jitter'
        variance = np.var(feature_vector)
        
        # If variance is unusually high (simulated threshold), flag as suspicious
        if variance > 0.15: # Arbitrary threshold for synthetic features
            self.consecutive_jitter_count += 1
            if self.consecutive_jitter_count >= self.alert_threshold:
                if self.logger:
                    self.logger.log("WARNING", "protection", "Adversarial noise pattern detected!")
                return True
        else:
            self.consecutive_jitter_count = 0
            
        return False

    def get_security_status(self):
        """
        Return the current security posture.
        """
        if self.consecutive_jitter_count > 0:
            return f"ELEVATED RISK (Jitter: {self.consecutive_jitter_count})"
        return "SECURE"
