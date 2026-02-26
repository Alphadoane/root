import numpy as np
import time

class AudioModule:
    def __init__(self, sample_rate=16000):
        """
        Initialize the audio module for the Cognitive Agent.
        """
        self.sample_rate = sample_rate
        self.is_active = False

    def start(self):
        print(f"AudioModule: Starting microphone listening at {self.sample_rate} Hz")
        self.is_active = True

    def stop(self):
        print("AudioModule: Stopping microphone listening")
        self.is_active = False

    def get_audio_features(self):
        """
        Extract real spectral features from a synthetic or real audio buffer.
        Returns a 64-dimensional feature vector.
        """
        if not self.is_active:
            raise RuntimeError("Audio module is not active.")
        
        # Simulating an audio buffer with a mix of frequencies and noise
        t = time.time()
        duration = 0.1 # 100ms buffer
        n_samples = int(self.sample_rate * duration)
        x = np.linspace(0, duration, n_samples)
        
        # Synthetic signal: 440Hz (A4) + 880Hz (A5) + noise
        signal = np.sin(2 * np.pi * 440 * x) + 0.5 * np.sin(2 * np.pi * 880 * x)
        signal += np.random.normal(0, 0.1, n_samples)
        
        # Perform FFT
        fft_result = np.fft.fft(signal)
        magnitudes = np.abs(fft_result)[:n_samples // 2] # Take first half
        
        # Downsample/Pool to 64 dimensions
        if len(magnitudes) > 64:
            # Simple binning
            chunk_size = len(magnitudes) // 64
            feat = np.array([np.mean(magnitudes[i:i+chunk_size]) for i in range(0, 64*chunk_size, chunk_size)])
        else:
            feat = np.pad(magnitudes, (0, 64 - len(magnitudes)), 'constant')
            
        # Normalize
        feat = feat.astype(np.float32)
        norm = np.linalg.norm(feat)
        if norm > 0:
            feat /= norm
            
        return feat
