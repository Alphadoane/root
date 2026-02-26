import time
import sys
import numpy as np

# Attempt to import the secure rust core
try:
    import rust_core
    RUST_CORE_AVAILABLE = True
    print("SUCCESS: rust_core module loaded.")
except ImportError:
    RUST_CORE_AVAILABLE = False
    print("WARNING: rust_core module not found. Secure logging and storage will be simulated.", file=sys.stderr)

from vision import VisionModule
from audio import AudioModule
from memory import MemorySystem
from scenario import ScenarioAnalyzer
from meta import MetaCognitiveModule
from analytics import PredictiveAnalyzer
from protection import ProtectionModule
from decision import DecisionModule
from linguistics import LinguisticsModule

class PerceptionState:
    def __init__(self, vision_feat, audio_feat):
        self.vision = vision_feat
        self.audio = audio_feat
        self.timestamp = time.time()
        self.combined = np.concatenate([vision_feat, audio_feat])

    def get_summary(self):
        v_entropy = -np.sum(self.vision * np.log(self.vision + 1e-9))
        a_energy = np.sum(self.audio**2)
        return f"V-Entropy: {v_entropy:.2f}, A-Energy: {a_energy:.2f}"

def main():
    print("Initializing Evolutionary Cognitive Agent - Phase 2")
    
    # Initialize Core Interfaces
    if RUST_CORE_AVAILABLE:
        try:
            logger = rust_core.EventLogger("agent_events.log")
            storage = rust_core.SecureStorage()
            logger.log("INFO", "system", "Agent initialized with secure Rust core.")
            # Verify security storage
            storage.store("init_status", "success")
        except Exception as e:
            print(f"CRITICAL: Failed to initialize Rust components: {e}", file=sys.stderr)
            logger = None
            storage = None
    else:
        logger = None
        storage = None
        print("[MOCK SECURE LOG]: INFO - system - Agent initialized (Simulated).")

    # Initialize Cognitive Layers
    vision = VisionModule()
    audio = AudioModule()
    memory = MemorySystem(storage, logger)
    analyzer = ScenarioAnalyzer(logger)
    meta = MetaCognitiveModule(logger)
    predictor = PredictiveAnalyzer(logger)
    protector = ProtectionModule(storage, logger)
    decider = DecisionModule(logger)
    linguist = LinguisticsModule(logger)

    print("Starting perception modules...")
    vision.start()
    audio.start()

    if logger:
        logger.log("INFO", "system", "Cognitive stack (Layers 1-7) online.")
        linguist.speak("System initialized. All cognitive layers operational.")
    else:
        print("[MOCK SECURE LOG]: INFO - system - Modules started.")
        linguist.speak("Cognitive system online in simulation mode.")

    try:
        # Full 6-Layer Cognitive Loop
        print("\n--- Optimized Cognitive Stack Online ---")
        history_combined = [] # For Z-score calculation
        
        for i in range(20):
            try:
                time.sleep(1)
                t_start = time.time()
                
                # Sensory Acquisition
                v_feat = vision.get_frame_features()
                a_feat = audio.get_audio_features()
                
                # Robustness Step: Check for zero/null inputs
                if np.sum(v_feat) == 0 and np.sum(a_feat) == 0:
                    if logger: logger.log("WARNING", "system", "Blank sensory input detected. Using last state fallback.")
                    p_state = memory.stm[-1][1] if memory.stm else PerceptionState(v_feat, a_feat)
                else:
                    p_state = PerceptionState(v_feat, a_feat)
                
                # Robustness Step: Sensory Validation (Outlier Detection)
                # We use a simple Z-score check if we have enough history
                combined = p_state.combined
                if len(history_combined) >= 10:
                    history_np = np.array(history_combined)
                    mean = np.mean(history_np, axis=0)
                    std = np.std(history_np, axis=0) + 1e-6
                    z_scores = np.abs((combined - mean) / std)
                    if np.mean(z_scores) > 3.0: # High global outlier
                       if logger: logger.log("CRITICAL", "sensor", f"Sensory outlier detected (Z={np.mean(z_scores):.2f})")
                
                history_combined.append(combined)
                if len(history_combined) > 20: history_combined.pop(0)

                # Layer 5: Cyber Protection
                protector.verify_state(f"tick_{i}_feat_hash", "STUB")
                is_malicious = protector.detect_adversarial_noise(p_state.combined)
                posture = protector.get_security_status()
                
                # Layer 4: Predictive Analytics
                trends = predictor.analyze_trends(memory.stm)
                
                # Layer 3: Meta-cognitive Update
                params = meta.update(p_state)
                
                # Layer 1: Recall (Vectorized)
                match, sim = memory.recall_similar(p_state.combined, threshold=params["recall_threshold"])
                
                # Layer 2: Scenario Analysis 
                scenarios = analyzer.analyze(p_state, match)
                optimal = scenarios[0]
                
                # Layer 6: Decision Intelligence
                command = decider.determine_action(optimal, posture)
                
                # Layer 3: Store prediction
                meta.set_prediction(optimal)
                
                t_end = time.time()
                latency = (t_end - t_start) * 1000
                
                sec_tag = " [!!]" if is_malicious else ""
                print(f"Tick {i+1}: {p_state.get_summary()}{sec_tag} | Latency: {latency:.1f}ms")
                print(f"  > Memory: {'Match ('+str(round(sim,2))+')' if match else 'No Match'}")
                print(f"  > Executive: {command} ({decider.get_action_description()})")
                
                if (i+1) % 5 == 0:
                    reflection = meta.get_reflection()
                    print(f"  >>> Reflect: {reflection} | Health: {posture}")
                    linguist.speak(f"Status update: {reflection}")
                
                # Update memory
                memory.add_perception(p_state)
                
                # Update integrity storage
                if storage:
                    storage.store(f"tick_{i+1}_feat_hash", "STUB")

            except Exception as e:
                msg = f"COGNITIVE_FAULT at tick {i+1}: {e}"
                if logger: logger.log("ERROR", "system", msg)
                print(f"  !!! {msg}")
                time.sleep(0.5) # Cooling down before retry
                continue 
                
    except KeyboardInterrupt:
        print("\nInterrupt received. Shutting down...")
    
    finally:
        vision.stop()
        audio.stop()
        if logger:
            logger.log("INFO", "system", "Agent gracefully shut down.")
        else:
            print("[MOCK SECURE LOG]: INFO - system - Agent gracefully shut down.")

if __name__ == "__main__":
    main()
