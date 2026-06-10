from PIL import Image, ImageDraw

def create_placeholder_bg(path):
    width, height = 1920, 1080
    image = Image.new('RGB', (width, height), color=(135, 206, 235))  # Sky Blue
    draw = ImageDraw.Draw(image)
    
    # Add some simple "clouds" (white circles)
    draw.ellipse((200, 200, 500, 400), fill=(255, 255, 255))
    draw.ellipse((800, 100, 1200, 300), fill=(255, 255, 255))
    draw.ellipse((1400, 300, 1700, 500), fill=(255, 255, 255))
    
    image.save(path)
    print(f"Created placeholder background at {path}")

if __name__ == "__main__":
    create_placeholder_bg("assets/background.png")
