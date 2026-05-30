import os
from src.converter import convert_pdf_to_jpg
from src.detector import DrawingAnalyzer
from src.ballooner import Ballooner

def run_pipeline(pdf_filename):
    input_dir = "data/input"
    processed_dir = "data/processed"
    output_dir = "data/output"
    
    # 1. Convert
    image_paths = convert_pdf_to_jpg(pdf_filename, input_dir, processed_dir)
    
    # 2. Initialize Tools
    analyzer = DrawingAnalyzer()
    artist = Ballooner(balloon_color=(200, 50, 0), radius=25) # Blue balloons
    
    for img_path in image_paths:
        # 3. Analyze: Find points for 177, R51, 90 deg, etc.
        points = analyzer.detect_dimension_points(img_path)
        
        # 4. Balloon & Verify: Draw balloons without mixing
        output_filename = os.path.basename(img_path).replace(".jpg", "_ballooned.jpg")
        output_path = os.path.join(output_dir, output_filename)
        
        artist.draw_balloons(img_path, points, output_path)

if __name__ == "__main__":
    target_file = "pdf_rad00460_drw.pdf"
    run_pipeline(target_file)
    