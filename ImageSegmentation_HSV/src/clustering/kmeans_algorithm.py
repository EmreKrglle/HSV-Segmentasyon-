import numpy as np
import time

def run_kmeans(pixels_hsv, initial_centroids, max_iterations):
    centroids = initial_centroids.copy()
    pixel_count = len(pixels_hsv)
    assignment = np.zeros(pixel_count, dtype=int)
    start_time_kmeans = time.time()

    for iteration in range(1, max_iterations + 1):
        iter_start_time = time.time()
        previous_centroids = centroids.copy()

        h_pixels = pixels_hsv[:, 0]
        h_centroids = centroids[:, 0]
        h_diff_abs = np.abs(h_pixels[:, np.newaxis] - h_centroids)
        h_dist_sq = np.minimum(h_diff_abs, 180.0 - h_diff_abs)**2

        s_pixels = pixels_hsv[:, 1]
        s_centroids = centroids[:, 1]
        s_dist_sq = (s_pixels[:, np.newaxis] - s_centroids)**2

        v_pixels = pixels_hsv[:, 2]
        v_centroids = centroids[:, 2]
        v_dist_sq = (v_pixels[:, np.newaxis] - v_centroids)**2

        total_dist_sq = h_dist_sq + s_dist_sq + v_dist_sq
        assignment = np.argmin(total_dist_sq, axis=1)

        for i in range(len(centroids)):
            cluster_pixels_hsv = pixels_hsv[assignment == i]
            if len(cluster_pixels_hsv) > 0:
                centroids[i] = np.mean(cluster_pixels_hsv, axis=0)
            else:
                print(f"Warning: Cluster {i} became empty during iteration {iteration}.")
                centroids[i] = previous_centroids[i]
        
        iter_time = time.time() - iter_start_time
        print(f"Iteration: {iteration}/{max_iterations} completed ({iter_time:.2f} seconds).")

        if np.allclose(centroids, previous_centroids, atol=0.5):
            print(f"Centroids converged at iteration {iteration}.")
            break

    kmeans_time = time.time() - start_time_kmeans
    return centroids, assignment, kmeans_time