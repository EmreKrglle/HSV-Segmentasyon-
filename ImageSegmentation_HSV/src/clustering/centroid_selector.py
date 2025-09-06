import pandas as pd
import numpy as np
from .hsv_converter import hsv_distance_scalar

def first_centroid_selector(img_hsv_input):
    def gap_finding(img_hsv_gap):
        v_values = img_hsv_gap[:, 2]
        unique_vals, counts = np.unique(v_values, return_counts=True)
        low_count = 0
        high_count = 0
        for val, count in zip(unique_vals, counts):
            if val < 128:
                low_count += count
            else:
                high_count += count
        return 5 if low_count > high_count else 20

    gap = gap_finding(img_hsv_input)
    h_ch_local = img_hsv_input[:, 0]
    s_ch_local = img_hsv_input[:, 1]
    v_ch_local = img_hsv_input[:, 2]

    df = pd.DataFrame({"h": h_ch_local.flatten(), "s": s_ch_local.flatten(), "v": v_ch_local.flatten()})
    df["h_bin"] = (df["h"] // gap) * gap
    df["s_bin"] = (df["s"] // gap) * gap
    df["v_bin"] = (df["v"] // gap) * gap
    bin_counts = df.groupby(["h_bin", "s_bin", "v_bin"]).size().reset_index(name="count")
    bin_frequency = bin_counts.sort_values("count", ascending=False)
    return bin_frequency

def next_centroid(bin_frequency, n_clusters):
    centroids_dataframe = pd.DataFrame(bin_frequency.iloc[0][["h_bin", "s_bin", "v_bin"]]).T.reset_index(drop=True)
    for _ in range(n_clusters - 1):
        all_min_distances = []
        num_candidates = min(len(bin_frequency), 20)
        for i in range(num_candidates):
            point = bin_frequency.iloc[i][["h_bin", "s_bin", "v_bin"]].values
            distances_to_existing = [hsv_distance_scalar(point, centroids_dataframe.iloc[j].values) for j in range(len(centroids_dataframe))]
            all_min_distances.append(min(distances_to_existing))
        max_distance_index = np.argmax(all_min_distances)
        new_centroid_dataframe = pd.DataFrame(bin_frequency.iloc[max_distance_index][["h_bin", "s_bin", "v_bin"]]).T
        centroids_dataframe = pd.concat([centroids_dataframe, new_centroid_dataframe], ignore_index=True)
    return centroids_dataframe.values.astype(np.float32)