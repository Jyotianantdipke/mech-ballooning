import cv2
import numpy as np

class Ballooner:
    def __init__(self, balloon_color=(255, 0, 0), radius=30):
        self.color = balloon_color  # Blue in BGR
        self.radius = radius
        self.placed_balloons = [] # Stores (x, y, r) to check for overlaps

    def is_overlapping(self, x, y):
        """Checks if a new balloon overlaps with any previously placed balloons."""
        for (bx, by, br) in self.placed_balloons:
            distance = np.sqrt((x - bx)**2 + (y - by)**2)
            if distance < (self.radius * 2.5): # 2.5x radius buffer
                return True
        return False

    def find_clear_spot(self, start_x, start_y, image_shape):
        """Moves in a spiral to find a spot that doesn't overlap."""
        x, y = start_x, start_y
        angle = 0
        step = 5
        iteration = 0
        
        while self.is_overlapping(x, y) and iteration < 100:
            # Spiral math: move outward as we rotate
            dist = step * iteration
            x = int(start_x + dist * np.cos(angle))
            y = int(start_y + dist * np.sin(angle))
            angle += 0.5
            iteration += 1
            
            # Keep within image bounds
            x = max(self.radius, min(x, image_shape[1] - self.radius))
            y = max(self.radius, min(y, image_shape[0] - self.radius))
            
        return x, y

    def draw_balloons(self, image_path, points, output_path):
        img = cv2.imread(image_path)
        h, w, _ = img.shape
        self.placed_balloons = []

        for i, pt in enumerate(points):
            target_x, target_y = pt['center']
            
            # 1. Find a clear spot for the balloon (offset from the dimension)
            # We start 60px away so we don't cover the number '177' or 'R51'
            bx, by = self.find_clear_spot(target_x + 60, target_y - 60, (h, w))
            
            # 2. Draw Leader Line (Point to the dimension)
            cv2.line(img, (target_x, target_y), (bx, by), self.color, 2)
            
            # 3. Draw Blue Balloon
            cv2.circle(img, (bx, by), self.radius, self.color, -1) # Filled circle
            
            # 4. Add White Number (1, 2, 3...)
            text = str(i + 1)
            font = cv2.FONT_HERSHEY_SIMPLEX
            t_size = cv2.getTextSize(text, font, 0.7, 2)[0]
            tx = bx - t_size[0] // 2
            ty = by + t_size[1] // 2
            cv2.putText(img, text, (tx, ty), font, 0.7, (255, 255, 255), 2)
            
            # Record this balloon location
            self.placed_balloons.append((bx, by, self.radius))

        cv2.imwrite(output_path, img)
        print(f"Final ballooned drawing saved to: {output_path}")