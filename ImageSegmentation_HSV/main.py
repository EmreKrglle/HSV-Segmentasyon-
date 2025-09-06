import time
import pandas as pd
import numpy as np
import cv2

from src.preprocessing.image_loader import load_image
from src.preprocessing.resizer import resize_image
from src.clustering.hsv_converter import convert_to_hsv_and_get_pixels
from src.clustering.centroid_selector import first_centroid_selector, next_centroid
from src.visualization.plotter import plot_hsv
from src.clustering.kmeans_algorithm import run_kmeans
from src.output.segmentation import create_segmented_image

RESIZE_IMAGE = True
MAX_IMAGE_DIM = 400
PLOT_SAMPLE_SIZE = 10000
k_clusters = 3
max_iterations = 8

def main():
    start_time_total = time.time()

    img_original = load_image("1.jpeg")
    img = resize_image(img_original, RESIZE_IMAGE, MAX_IMAGE_DIM)

    pixels_hsv, pixel_count = convert_to_hsv_and_get_pixels(img)

    start_time_init = time.time()
    bin_frequency = first_centroid_selector(pixels_hsv)
    initial_centroids = next_centroid(bin_frequency, k_clusters)
    print(f"Initial centroids selected ({time.time() - start_time_init:.2f} seconds).")
    print("Initial centroids (HSV - bin centers):")
    print(initial_centroids)

    plot_hsv(pixels_hsv, initial_centroids, PLOT_SAMPLE_SIZE)

    print(f"Starting K-means algorithm (k={k_clusters}, max_iter={max_iterations}) in HSV space...")
    final_centroids, assignment, kmeans_time = run_kmeans(pixels_hsv, initial_centroids, max_iterations)
    print(f"K-means completed ({kmeans_time:.2f} seconds).")
    print("Final centroids (HSV):")
    print(final_centroids)

    create_segmented_image(img_original, final_centroids, assignment, RESIZE_IMAGE)

    total_time = time.time() - start_time_total
    print(f"\nProgram finished in {total_time:.2f} seconds.")

if __name__ == "__main__":
    main()