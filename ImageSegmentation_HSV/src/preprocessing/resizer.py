import cv2
import time

def resize_image(img, resize_flag, max_dim):
    if not resize_flag:
        return img.copy()

    start_time_resize = time.time()
    height, width = img.shape[:2]

    if max(height, width) > max_dim:
        scale = max_dim / max(height, width)
        img_resized = cv2.resize(img, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
        print(f"Image resized from {width}x{height} to {img_resized.shape[1]}x{img_resized.shape[0]} ({time.time() - start_time_resize:.2f} seconds).")
        return img_resized
    else:
        print("Image already small enough, no resizing performed.")
        return img.copy()