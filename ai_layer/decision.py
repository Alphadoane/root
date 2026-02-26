class DecisionModule:
    def __init__(self, logger):
        """
        Initialize the Structured Decision Intelligence module (Layer 6).
        """
        self.logger = logger
        self.current_action = "STABILIZE"

    def determine_action(self, optimal_scenario, security_posture):
        """
        Synthesizes the optimal predicted scenario and the current security posture 
        to select the final system command.
        """
        # Security Override (Layer 5)
        if "RISK" in security_posture or security_posture == "ADVERSARIAL":
            self.current_action = "DEFEND"
        # Intelligent Action Selection (Layer 2 Utility)
        elif optimal_scenario.name == "Evolution" and optimal_scenario.utility > 1.2:
            self.current_action = "EXPLORE"
        elif optimal_scenario.name == "EntropySurge":
            self.current_action = "OPTIMIZE"
        else:
            self.current_action = "STABILIZE"

        if self.logger:
            self.logger.log("INFO", "decision", f"Executive Command: {self.current_action}")
            
        return self.current_action

    def get_action_description(self):
        """
        Returns a human-readable description of the current system action.
        """
        descriptions = {
            "STABILIZE": "Maintaining homeostasis and steady state.",
            "EXPLORE": "Seeking increased feature resolution and pattern discovery.",
            "DEFEND": "Activating cyber-hardening and sensory filtering.",
            "OPTIMIZE": "Refining internal processing weights for peak utility."
        }
        return descriptions.get(self.current_action, "Unknown Action")
