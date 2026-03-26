import cv2

def crop_object(image_path, results):
    img = cv2.imread(image_path)

    boxes = results.boxes.xyxy.cpu().numpy()

    if len(boxes) == 0:
        return image_path

    x1, y1, x2, y2 = map(int, boxes[0])
    cropped = img[y1:y2, x1:x2]

    output_path = "images/output/cropped.png"
    cv2.imwrite(output_path, cropped)

    return output_path