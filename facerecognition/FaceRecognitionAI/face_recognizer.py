import os
import cv2
import numpy as np

# Try to import the optional high-quality `face_recognition` package.
try:
    import face_recognition  # type: ignore
    _HAS_FACE_RECOG = True
except Exception:
    face_recognition = None
    _HAS_FACE_RECOG = False


class FaceRecognizer:
    """
    A class to handle face recognition, encoding known faces, and matching unknown faces.
    """
    def __init__(self, known_faces_dir: str):
        self.known_faces_dir = known_faces_dir
        self.known_encodings = []
        self.known_names = []
        self.known_face_files = []
        
        # Ensure directory exists
        if not os.path.exists(self.known_faces_dir):
            os.makedirs(self.known_faces_dir)

    def load_known_faces(self):
        """
        Loads images from the known_faces directory and computes their encodings.
        """
        self.known_encodings = []
        self.known_names = []
        self.known_face_files = []
        
        valid_extensions = ('.jpg', '.jpeg', '.png', '.webp')
        
        for file_name in os.listdir(self.known_faces_dir):
            if file_name.lower().endswith(valid_extensions):
                file_path = os.path.join(self.known_faces_dir, file_name)
                try:
                    if _HAS_FACE_RECOG:
                        # Use the high-quality face_recognition encoding when available
                        image = face_recognition.load_image_file(file_path)
                        encodings = face_recognition.face_encodings(image)
                        if len(encodings) > 0:
                            self.known_encodings.append(encodings[0])
                            name = os.path.splitext(file_name)[0].replace('_', ' ').title()
                            self.known_names.append(name)
                            self.known_face_files.append(file_name)
                    else:
                        # Fallback: load image with OpenCV and compute a simple normalized
                        # grayscale embedding (resize -> flatten -> L2-normalize).
                        img = cv2.imread(file_path)
                        if img is None:
                            continue
                        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                        face_crop = cv2.resize(gray, (128, 128), interpolation=cv2.INTER_LINEAR)
                        vec = face_crop.astype(np.float32).flatten()
                        norm = np.linalg.norm(vec)
                        if norm > 0:
                            vec = vec / norm
                        self.known_encodings.append(vec)
                        name = os.path.splitext(file_name)[0].replace('_', ' ').title()
                        self.known_names.append(name)
                        self.known_face_files.append(file_name)
                except Exception as e:
                    print(f"Error loading known face image {file_name}: {e}")
                    
        return self.known_names

    def delete_known_face(self, file_name: str):
        """
        Deletes a known face image file from the known_faces directory.
        """
        target_path = os.path.join(self.known_faces_dir, file_name)
        if os.path.exists(target_path):
            os.remove(target_path)
            self.load_known_faces()
            return True
        return False

    def cv2_box_to_face_recognition(self, box):
        """
        Converts OpenCV bounding box (x, y, w, h) to face_recognition format (top, right, bottom, left).
        """
        x, y, w, h = box
        return (y, x + w, y + h, x)

    def recognize_faces(self, rgb_image: np.ndarray, cv2_boxes: list, tolerance: float = 0.6):
        """
        Recognizes faces in the image based on bounding boxes detected by OpenCV.
        
        Args:
            rgb_image (np.ndarray): The input RGB image.
            cv2_boxes (list of tuples): List of (x, y, w, h) bounding boxes.
            tolerance (float): Distance threshold for face matching (lower is stricter).
            
        Returns:
            list of str: List of recognized names (or "Unknown") corresponding to each box.
        """
        if not self.known_encodings or not cv2_boxes:
            return ["Unknown"] * len(cv2_boxes)

        # If high-quality library is available, delegate to it
        if _HAS_FACE_RECOG:
            face_locations = [self.cv2_box_to_face_recognition(box) for box in cv2_boxes]
            face_encodings = face_recognition.face_encodings(rgb_image, face_locations)

            face_names = []
            for face_encoding in face_encodings:
                matches = face_recognition.compare_faces(self.known_encodings, face_encoding, tolerance=tolerance)
                name = "Unknown"
                face_distances = face_recognition.face_distance(self.known_encodings, face_encoding)
                if len(face_distances) > 0:
                    best_match_index = np.argmin(face_distances)
                    if matches[best_match_index]:
                        name = self.known_names[best_match_index]
                face_names.append(name)

            while len(face_names) < len(cv2_boxes):
                face_names.append("Unknown")
            return face_names

        # Fallback simple matcher (no dlib): compute normalized grayscale vectors for each
        # detected box and match by cosine similarity against known encodings.
        face_names = []
        for box in cv2_boxes:
            x, y, w, h = box
            # Ensure coords are within image bounds
            h_img, w_img = rgb_image.shape[:2]
            x1 = max(0, x)
            y1 = max(0, y)
            x2 = min(w_img, x + w)
            y2 = min(h_img, y + h)

            crop = rgb_image[y1:y2, x1:x2]
            if crop.size == 0:
                face_names.append("Unknown")
                continue

            gray = cv2.cvtColor(crop, cv2.COLOR_RGB2GRAY)
            resized = cv2.resize(gray, (128, 128), interpolation=cv2.INTER_LINEAR)
            vec = resized.astype(np.float32).flatten()
            norm = np.linalg.norm(vec)
            if norm > 0:
                vec = vec / norm

            # Compute cosine similarities with known encodings
            sims = []
            for known in self.known_encodings:
                # Known encodings may be using face_recognition (128-d floats) or our fallback vectors
                k = np.asarray(known)
                # If shapes differ, skip
                if k.shape != vec.shape:
                    # Try to reshape/resize if known is an image-vector of different length
                    try:
                        k_resized = cv2.resize(k.reshape(int(np.sqrt(k.size)), int(np.sqrt(k.size))), (128, 128)).astype(np.float32).flatten()
                        k = k_resized
                    except Exception:
                        sims.append(-1.0)
                        continue
                knorm = np.linalg.norm(k)
                if knorm > 0:
                    k = k / knorm
                sims.append(float(np.dot(k, vec)))

            if len(sims) == 0:
                face_names.append("Unknown")
                continue

            best_idx = int(np.argmax(sims))
            best_sim = sims[best_idx]

            # Map tolerance (0.1..1.0) to a similarity threshold: higher tolerance -> easier match
            sim_threshold = 0.4 + (1.0 - tolerance) * 0.5
            if best_sim >= sim_threshold:
                face_names.append(self.known_names[best_idx])
            else:
                face_names.append("Unknown")

        return face_names
