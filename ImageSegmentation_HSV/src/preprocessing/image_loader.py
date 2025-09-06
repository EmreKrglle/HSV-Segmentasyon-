import cv2

def load_image(file_path):
    img_original = cv2.imread(file_path)
    if img_original is None:
        print(f"Error: Image could not be loaded! Check the path for '{file_path}'.")
        exit()
    return img_original