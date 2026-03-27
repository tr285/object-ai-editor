import cv2

def apply_color(image_path, action):
    img = cv2.imread(image_path)

    if img is None:
        return image_path

    # brightness
    if "brightness" in action:
        if action["brightness"] == "increase":
            img = cv2.convertScaleAbs(img, alpha=1.2, beta=30)
        elif action["brightness"] == "decrease":
            img = cv2.convertScaleAbs(img, alpha=0.8, beta=-30)

    # color
    if "color" in action:
        overlay = img.copy()

        if action["color"] == "red":
            overlay[:, :, 2] = 255
        elif action["color"] == "blue":
            overlay[:, :, 0] = 255
        elif action["color"] == "green":
            overlay[:, :, 1] = 255

        img = cv2.addWeighted(overlay, 0.5, img, 0.5, 0)

    # rotate
    if action.get("transform") == "rotate":
        img = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

    path = "images/output/modified.png"
    cv2.imwrite(path, img)

    return path