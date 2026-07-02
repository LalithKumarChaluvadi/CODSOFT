import cv2
import numpy as np

class FaceDetector:
    """
    A class to handle face detection using OpenCV's Haar Cascade classifier.
    """
    def __init__(self):
        # Retrieve the pre-installed Haar Cascade XML path from OpenCV
        cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        self.face_cascade = cv2.CascadeClassifier(cascade_path)
        
        if self.face_cascade.empty():
            raise IOError(f"Failed to load Haar Cascade classifier from {cascade_path}")

    def detect_faces(self, image: np.ndarray, scale_factor: float = 1.1, min_neighbors: int = 5):
        """
        Detects faces in an image and returns bounding boxes with confidence scores.
        
        Args:
            image (np.ndarray): The input BGR or RGB image.
            scale_factor (float): Parameter specifying how much the image size is reduced at each image scale.
            min_neighbors (int): Parameter specifying how many neighbors each candidate rectangle should have to retain it.
            
        Returns:
            list of dict: A list of detected faces, where each dict has:
                          - 'box': (x, y, w, h) bounding box coordinates.
                          - 'confidence': Estimated confidence score (float, 0-100).
        """
        # Convert image to grayscale for Haar detection
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image

        detections = []
        
        try:
            # detectMultiScale3 returns (rectangles, rejectLevels, levelWeights)
            # levelWeights represents the strength/confidence of the detection
            faces, reject_levels, level_weights = self.face_cascade.detectMultiScale3(
                gray,
                scaleFactor=scale_factor,
                minNeighbors=min_neighbors,
                outputRejectLevels=True
            )
            
            for i, (x, y, w, h) in enumerate(faces):
                # Calculate a confidence score from level_weights
                # Haar weights are typically unbounded floats (commonly between 0 and 15+).
                # We can normalize it to a 0-100 range with a sigmoid or linear clamping.
                raw_weight = level_weights[i] if len(level_weights) > i else 1.0
                if hasattr(raw_weight, "__len__") or isinstance(raw_weight, (list, np.ndarray)):
                    raw_weight = raw_weight[0]
                raw_weight = float(raw_weight)
                
                # Simple empirical confidence mapping:
                # 0.0 -> 50%
                # 3.0 -> 80%
                # 5.0+ -> 95%+
                confidence = 50.0 + (raw_weight * 7.5)
                confidence = min(99.9, max(50.0, confidence))
                
                detections.append({
                    'box': (int(x), int(y), int(w), int(h)),
                    'confidence': round(confidence, 1)
                })
                
        except AttributeError:
            # Fallback to standard detectMultiScale if detectMultiScale3 is unavailable
            faces = self.face_cascade.detectMultiScale(
                gray,
                scaleFactor=scale_factor,
                minNeighbors=min_neighbors
            )
            for (x, y, w, h) in faces:
                # Since standard detection doesn't provide weights, use a reasonable default
                detections.append({
                    'box': (int(x), int(y), int(w), int(h)),
                    'confidence': 85.0
                })

        return detections
