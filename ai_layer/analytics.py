import numpy as np

class PredictiveAnalyzer:
    def __init__(self, logger):
        self.logger = logger
        self.trends = {
            "v_entropy_gradient": 0.0,
            "a_energy_gradient": 0.0
        }

    def analyze_trends(self, stm):
        """
        Calculates gradients for perception metrics over the short-term memory window using NumPy.
        """
        if len(stm) < 5:
            return self.trends

        # Vectorized extraction of recent values
        recent_vectors = np.array([v for _, v in stm[-5:]])
        v_feats = recent_vectors[:, :128]
        a_feats = recent_vectors[:, 128:]

        # Vectorized metrics
        # V-Entropy (Simplified for speed: sum of squares as energy proxy, or actual entropy if needed)
        recent_v = -np.sum(v_feats * np.log(np.abs(v_feats) + 1e-9), axis=1)
        recent_a = np.sum(a_feats**2, axis=1)

        # Vectorized gradient calculation
        self.trends["v_entropy_gradient"] = (recent_v[-1] - recent_v[0]) / 5
        self.trends["a_energy_gradient"] = (recent_a[-1] - recent_a[0]) / 5

        if self.logger and (abs(self.trends["v_entropy_gradient"]) > 0.5 or abs(self.trends["a_energy_gradient"]) > 0.1):
            self.logger.log("INFO", "analytics", f"Trend detected: V-Grad={self.trends['v_entropy_gradient']:.2f}, A-Grad={self.trends['a_energy_gradient']:.2f}")

        return self.trends

    def detect_anomaly(self, current_state, stm):
        """
        Identifies deviations from the moving average using NumPy.
        """
        if len(stm) < 10:
            return False

        # Vectorized magnitude calculation
        recent_vectors = np.array([v for _, v in stm[-10:]])
        magnitudes = np.linalg.norm(recent_vectors, axis=1)
        avg_mag = np.mean(magnitudes)
        curr_mag = np.linalg.norm(current_state.combined)

        if abs(curr_mag - avg_mag) > (avg_mag * 0.5):
            if self.logger:
                self.logger.log("WARNING", "analytics", f"Anomaly detected! Mag Delta: {abs(curr_mag - avg_mag):.2f}")
            return True
        return False
