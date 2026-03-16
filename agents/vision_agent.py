from models.vision_model import analyze_image

def vision_agent(image_path):
    result = analyze_image(image_path)
    return result