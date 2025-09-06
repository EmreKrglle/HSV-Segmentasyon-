import cv2
import numpy as np

def convert_to_hsv_and_get_pixels(img_bgr):
    img_hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    h_channel, s_channel, v_channel = cv2.split(img_hsv)
    pixels_hsv = np.vstack((h_channel.flatten(), s_channel.flatten(), v_channel.flatten())).T.astype(np.float32)
    pixel_count = len(pixels_hsv)
    print(f"Number of pixels to process: {pixel_count}")
    return pixels_hsv, pixel_count

def hsv_distance_scalar(p1, p2):
    p1 = np.array(p1, dtype=np.float32)
    p2 = np.array(p2, dtype=np.float32)
    h_diff = min(abs(p1[0] - p2[0]), 180 - abs(p1[0] - p2[0]))
    s_diff = abs(p1[1] - p2[1])
    v_diff = abs(p1[2] - p2[2])
    return np.sqrt(h_diff**2 + s_diff**2 + v_diff**2)