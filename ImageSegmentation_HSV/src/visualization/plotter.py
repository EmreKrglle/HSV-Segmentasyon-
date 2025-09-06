import matplotlib.pyplot as plt
import numpy as np
import time
import cv2

def plot_hsv(img_hsv, centroids_to_plot, plot_sample_size):
    start_time_plot = time.time()
    h_plot_all = img_hsv[:, 0].flatten()
    s_plot_all = img_hsv[:, 1].flatten()
    v_plot_all = img_hsv[:, 2].flatten()
    num_pixels_total = len(h_plot_all)

    if num_pixels_total > plot_sample_size:
        print(f"Sampling {plot_sample_size} random pixels out of {num_pixels_total} for 3D plot...")
        indices = np.random.choice(num_pixels_total, plot_sample_size, replace=False)
        h_plot = h_plot_all[indices]
        s_plot = s_plot_all[indices]
        v_plot = v_plot_all[indices]
    else:
        h_plot, s_plot, v_plot = h_plot_all, s_plot_all, v_plot_all

    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    ax.scatter(h_plot, s_plot, v_plot, s=1, alpha=0.1, label='Pixels (Sample)')
    if centroids_to_plot is not None and len(centroids_to_plot) > 0:
        ax.scatter(centroids_to_plot[:, 0], centroids_to_plot[:, 1], centroids_to_plot[:, 2],
                   color='red', s=200, edgecolor='black', label='Centroids', depthshade=True)
    ax.set_title("HSV Color Distribution and Centroids")
    ax.set_xlabel("Hue (H)"); ax.set_ylabel("Saturation (S)"); ax.set_zlabel("Value (V)")
    ax.legend()
    print(f"3D Plot generated ({time.time() - start_time_plot:.2f} seconds).")
    plt.show()

def display_images(img_original, segmented_image_rgb, k_clusters):
    print("Displaying original and segmented images...")
    plt.figure(figsize=(12, 6))
    plt.subplot(121)
    plt.imshow(cv2.cvtColor(img_original, cv2.COLOR_BGR2RGB))
    plt.title('Original Image')
    plt.axis('off')
    plt.subplot(122)
    plt.imshow(segmented_image_rgb)
    plt.title(f'Segmented Image (k={k_clusters}, HSV K-means)')
    plt.axis('off')
    plt.tight_layout()
    plt.show()