import numpy as np
import time

class Scenario:
    def __init__(self, name, predicted_vector, probability, utility):
        self.name = name
        self.vector = predicted_vector
        self.probability = probability
        self.utility = utility

    def __repr__(self):
        return f"Scenario({self.name}, p={self.probability:.2f}, u={self.utility:.2f})"

class ScenarioAnalyzer:
    def __init__(self, logger):
        self.logger = logger
        
    def analyze(self, current_state, recalled_memory=None):
        """
        Generates and evaluates potential scenarios based on current perception 
         and past experiences (Layer 2 of the Cognitive Architecture).
        """
        scenarios = []
        
        # Scenario A: Homeostasis (Stability - current state continues)
        scenarios.append(Scenario(
            "Homeostasis",
            current_state.combined,
            0.7 if recalled_memory else 0.5,
            self._calculate_utility(current_state.vision, current_state.audio)
        ))
        
        # Scenario B: Evolution (Growth/Change - based on recalled transitions or noise)
        # In a real system, we'd look at the 'next' tick after the recalled memory.
        # Here we simulate by perturbing the current vector.
        evolved_vector = current_state.combined + np.random.normal(0, 0.05, current_state.combined.shape)
        scenarios.append(Scenario(
            "Evolution",
            evolved_vector,
            0.2,
            self._calculate_utility(evolved_vector[:128], evolved_vector[128:])
        ))
        
        # Scenario C: Entropy Surge (Degradation/Risk)
        surged_vector = current_state.combined + np.random.normal(0.2, 0.1, current_state.combined.shape)
        scenarios.append(Scenario(
            "EntropySurge",
            surged_vector,
            0.1,
            self._calculate_utility(surged_vector[:128], surged_vector[128:])
        ))
        
        # Sort by Utility * Probability
        scenarios.sort(key=lambda x: x.utility * x.probability, reverse=True)
        
        if self.logger:
            optimal = scenarios[0]
            self.logger.log("INFO", "scenario", f"Optimal Path: {optimal.name} (Value: {optimal.utility * optimal.probability:.4f})")
            
        return scenarios

    def _calculate_utility(self, vision, audio):
        """
        Simple utility function: Favors high energy and low entropy.
        """
        # Feature sums act as proxies for perception 'intensity' or 'order'
        v_entropy = -np.sum(vision * np.log(np.abs(vision) + 1e-9))
        a_energy = np.sum(audio**2)
        
        # Utility = Energy - Weighted Entropy (Order preservation)
        # Note: Entropy is typically high for complex patterns, low for noise 
        # but in this stub, higher entropy might mean more detected features.
        # We will define 'Optimal' as high feature count (V) and high energy (A).
        return a_energy + (v_entropy * 0.1)
