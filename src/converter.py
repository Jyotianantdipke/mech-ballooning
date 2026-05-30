import os
from pdf2image import convert_from_path

def convert_pdf_to_jpg(pdf_name, input_folder, output_folder, dpi=300):
    """
    Converts a PDF file to a JPEG image.
    """
    pdf_path = os.path.join(input_folder, pdf_name)
    print(f"Converting: {pdf_name}...")
    
    # Convert PDF pages to list of PIL images
    images = convert_from_path(pdf_path, dpi=dpi)
    
    saved_paths = []
    for i, image in enumerate(images):
        # Using the base name for the output image
        base_name = os.path.splitext(pdf_name)[0]
        output_name = f"{base_name}_page_{i+1}.jpg"
        output_path = os.path.join(output_folder, output_name)
        
        image.save(output_path, 'JPEG')
        saved_paths.append(output_path)
        print(f"Saved: {output_path}")
        
    return saved_paths