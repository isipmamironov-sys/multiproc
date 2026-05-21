import time
import os
from PIL import Image

def process_image(input_path, output_path):
    img = Image.open(input_path)
    img = img.rotate(90, expand=True)
    img = img.resize((800, 600), Image.LANCZOS)
    img = img.convert('L')
    img.save(output_path)

def create_test_images():
    os.makedirs('test_images', exist_ok=True)
    for i in range(10):
        img = Image.new('RGB', (1920, 1080), color=(i*25 % 255, i*50 % 255, i*75 % 255))
        img.save(f'test_images/img_{i}.jpg')

if __name__ == "__main__":
    os.makedirs('processed', exist_ok=True)
    create_test_images()
    
    test_files = [(f'test_images/img_{i}.jpg', f'processed/out_img_{i}.jpg') for i in range(10)]
    
    start = time.time()
    for in_path, out_path in test_files:
        process_image(in_path, out_path)
    seq_time = time.time() - start
    print(f"Sequential time: {seq_time:.4f} seconds")