import cv2
import numpy as np
import time

class VisionModule:
    def __init__(self, camera_index=0):
        """
        Initialize the vision module for the Cognitive Agent.
        """
        self.camera_index = camera_index
        self.cap = None
        self.is_active = False
        self.orb = cv2.ORB_create(nfeatures=128) # Limit to 128 features for Phase 2

    def start(self):
        print(f"VisionModule: Starting capture on camera {self.camera_index}")
        self.cap = cv2.VideoCapture(self.camera_index)
        if not self.cap.isOpened():
            print("VisionModule: Camera not found. Initializing synthetic frame engine.")
            self.cap = None
        self.is_active = True

    def stop(self):
        print("VisionModule: Stopping capture")
        self.is_active = False
        if self.cap:
            self.cap.release()
            self.cap = None

    def _generate_synthetic_frame(self):
        """
        Generates a synthetic frame with evolving geometric patterns.
        """
        frame = np.zeros((480, 640, 3), dtype=np.uint8)
        t = time.time()
        
        # Moving circle
        cx = int(320 + 200 * np.sin(t))
        cy = int(240 + 150 * np.cos(t))
        cv2.circle(frame, (cx, cy), 50, (0, 255, 0), -1)
        
        # Static rectangle with noise
        cv2.rectangle(frame, (100, 100), (200, 200), (255, 0, 0), 2)
        noise = np.random.randint(0, 50, (100, 100, 3), dtype=np.uint8)
        frame[100:200, 100:200] = cv2.add(frame[100:200, 100:200], noise)
        
        return frame

    def get_frame_features(self):
        """
        Extract real features from a frame (real or synthetic).
        Returns a normalized feature vector.
        """
        if not self.is_active:
            raise RuntimeError("Vision module is not active.")
        
        frame = None
        if self.cap:
            ret, frame = self.cap.read()
            if not ret:
                frame = self._generate_synthetic_frame()
        else:
            frame = self._generate_synthetic_frame()

        # Extract ORB keypoints and descriptors
        kp, des = self.orb.detectAndCompute(frame, None)
        
        if des is not None:
            # Flatten and pad/truncate to 128 dimensions
            feat = des.flatten().astype(np.float32)
            if len(feat) > 128:
                feat = feat[:128]
            elif len(feat) < 128:
                feat = np.pad(feat, (0, 128 - len(feat)), 'constant')
            
            # Normalize
            norm = np.linalg.norm(feat)
            if norm > 0:
                feat /= norm
            return feat
        else:
            return np.zeros(128, dtype=np.float32)

    def extract_features(self, frame):
        # Specific extraction logic could go here in Phase 3 (e.g., Torchvision)
        pass
