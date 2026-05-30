import easyocr
import cv2
import math

class DrawingAnalyzer:
    def __init__(self):
        # Initialize OCR with English; it handles numbers well
        self.reader = easyocr.Reader(['en'])

    def detect_dimension_points(self, image_path):
        """
        Analyzes the image to find text blocks (dimensions).
        Returns a list of dictionaries containing text and coordinates.
        """
        results = self.reader.readtext(image_path)
        dimension_points = []

        for (bbox, text, prob) in results:
            # Filter for text that looks like a dimension (contains numbers)
            if any(char.isdigit() for char in text) and prob > 0.4:
                # Calculate the center point of the text bounding box
                (tl, tr, br, bl) = bbox
                center_x = int((tl[0] + br[0]) / 2)
                center_y = int((tl[1] + br[1]) / 2)
                
                dimension_points.append({
                    "text": text,
                    "center": (center_x, center_y),
                    "bbox": bbox,
                    "confidence": prob
                })
        # Deduplicate nearby detections: keep highest-confidence per cluster
        dimension_points.sort(key=lambda d: d["confidence"], reverse=True)
        deduped = []
        taken_centers = []
        min_dist = 50  # pixels

        for dp in dimension_points:
            cx, cy = dp["center"]
            too_close = False
            for (tx, ty) in taken_centers:
                if math.hypot(cx - tx, cy - ty) < min_dist:
                    too_close = True
                    break
            if not too_close:
                deduped.append(dp)
                taken_centers.append((cx, cy))

        print(f"Detected {len(deduped)} potential ballooning points (deduped from {len(dimension_points)}).")
        return deduped