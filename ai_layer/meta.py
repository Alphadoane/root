import numpy as np
import time

class MetaCognitiveModule:
    def __init__(self, logger):
        """
        Initialize the Meta-cognition module (Layer 3 of the Cognitive Architecture).
        """
        self.logger = logger
        self.last_prediction = None
        self.adjustment_history = []
        
        # Adjustable parameters for other layers
        self.parameters = {
            "recall_threshold": 0.85,
            "exploration_weight": 0.2
        }

    def update(self, current_state):
        """
        Analyzes the delta between the last predicted optimal scenario and current reality.
        Adjusts system parameters to optimize future utility.
        """
        if self.last_prediction is None:
            return self.parameters

        # Calculate prediction error (Euclidean distance)
        error = np.linalg.norm(current_state.combined - self.last_prediction.vector)
        
        # Parameter Adaptation Logic
        # If error is high, we might need to be more conservative with recall
        # or increase exploration.
        adjustment_made = False
        if error > 0.5:
            # High error: Increase recall threshold to be more selective, 
            # and increase exploration to find better paths.
            self.parameters["recall_threshold"] = min(0.98, self.parameters["recall_threshold"] + 0.01)
            self.parameters["exploration_weight"] = min(0.5, self.parameters["exploration_weight"] + 0.05)
            adjustment_made = True
        elif error < 0.1:
            # Low error: We are stable, can afford to be less selective.
            self.parameters["recall_threshold"] = max(0.70, self.parameters["recall_threshold"] - 0.005)
            adjustment_made = True

        if adjustment_made and self.logger:
            self.logger.log("INFO", "meta", f"Adjusted parameters: error={error:.4f}, RT={self.parameters['recall_threshold']:.3f}")
            
        return self.parameters

    def set_prediction(self, optimal_scenario):
        """
        Store the current prediction for comparison in the next tick.
        """
        self.last_prediction = optimal_scenario

    def get_reflection(self):
        """
        Returns a high-level self-reflection on system health.
        """
        status = "STABLE" if self.parameters["recall_threshold"] < 0.90 else "UNSTABLE/ADAPTING"
        return f"System Mode: {status} | Precision Index: {1.0 - self.parameters['recall_threshold']:.4f}"
