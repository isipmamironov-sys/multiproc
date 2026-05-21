import time
import os
from PIL import Image
from multiprocessing import Pool

def process_image(args):
    input_path, output_path = args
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
    with Pool() as pool:
        pool.map(process_image, test_files)
    par_time = time.time() - start
    print(f"Parallel time: {par_time:.4f} seconds")