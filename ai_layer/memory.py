import numpy as np
import json
import time

class MemorySystem:
    def __init__(self, rust_storage, logger):
        """
        Initialize the Memory System (Layer 1 of the Cognitive Architecture).
        
        :param rust_storage: An instance of rust_core.SecureStorage
        :param logger: An instance of rust_core.EventLogger
        """
        self.storage = rust_storage
        self.logger = logger
        self.stm = []  # Short-Term Memory: list of (timestamp, perception_vector)
        self.stm_max_size = 50
        
    def add_perception(self, perception_state):
        """
        Add a perception state to short-term memory and persist it to long-term memory.
        """
        timestamp = perception_state.timestamp
        vector = perception_state.combined
        
        # Add to STM
        self.stm.append((timestamp, vector))
        if len(self.stm) > self.stm_max_size:
            self.stm.pop(0)
            
        # Persist to LTM (Secure Rust Storage)
        try:
            # We store the vector as a JSON string for Phase 3 simplicity
            memory_key = f"mem_{int(timestamp * 1000)}"
            data = {
                "timestamp": timestamp,
                "vector": vector.tolist(),
                "summary": perception_state.get_summary()
            }
            if self.storage:
                self.storage.store(memory_key, json.dumps(data))
                if self.logger:
                    self.logger.log("DEBUG", "memory", f"Persisted memory entry: {memory_key}")
        except Exception as e:
            if self.logger:
                self.logger.log("ERROR", "memory", f"Failed to persist memory: {e}")

    def recall_similar(self, current_vector, threshold=0.9):
        """
        Search STM for the most similar past perception using vectorized NumPy operations.
        Returns the most similar vector and the similarity score.
        """
        if not self.stm:
            return None, 0.0
            
        # Prepare current vector
        norm_curr = np.linalg.norm(current_vector)
        if norm_curr == 0: return None, 0.0
        v1 = current_vector / norm_curr
        
        # Vectorize past vectors
        past_matrices = np.array([v for _, v in self.stm])
        norms_past = np.linalg.norm(past_matrices, axis=1, keepdims=True)
        
        # Avoid division by zero
        norms_past[norms_past == 0] = 1.0
        v_past_normalized = past_matrices / norms_past
        
        # Calculate cosine similarities (dot product of normalized vectors)
        similarities = np.dot(v_past_normalized, v1)
        
        # Find best match
        idx = np.argmax(similarities)
        best_sim = similarities[idx]
        
        if best_sim >= threshold:
            best_ts, best_v = self.stm[idx]
            if self.logger:
                self.logger.log("INFO", "memory", f"Vectorized recall success: sim={best_sim:.4f}")
            return (best_ts, best_v), best_sim
            
        return None, best_sim
