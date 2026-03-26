import cv2
import numpy as np

def apply_color(image_path, action):
    img = cv2.imread(image_path)

    if img is None:
        return image_path

    overlay = img.copy()

    # 🎯 Brightness control
    if "brightness" in action:
        if action["brightness"] == "increase":
            img = cv2.convertScaleAbs(img, alpha=1.2, beta=30)
        elif action["brightness"] == "decrease":
            img = cv2.convertScaleAbs(img, alpha=0.8, beta=-30)

    # 🎨 Color control
    if "color" in action:
        color = action["color"]

        if color == "red":
            overlay[:, :, 2] = 255
        elif color == "blue":
            overlay[:, :, 0] = 255
        elif color == "green":
            overlay[:, :, 1] = 255

    # Blend
    output = cv2.addWeighted(overlay, 0.5, img, 0.5, 0)

    output_path = "images/output/modified.png"
    cv2.imwrite(output_path, output)

    return output_path