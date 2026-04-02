from ultralytics import YOLO
import cv2

def main():
    # ================== TRAIN ==================
    model = YOLO('yolov8n.pt') 

    print("Bắt đầu huấn luyện...")
    
    yaml_path =
    
    model.train(
        data=yaml_path,
        epochs=50,
        imgsz=640,
        batch=4,
        project='runs/train',
        name='cube_model'
    )

    print("Huấn luyện xong!")

    # ================== DETECT ==================
    print("Bắt đầu detect...")

    # load model đã train
    model = YOLO('runs/detect/train/cube_model/weights/best.pt')

    # đọc ảnh test
    img = cv2.imread("test.jpg")

    results = model(img)

    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # tính tâm
            cx = (x1 + x2) // 2
            cy = (y1 + y2) // 2

            print("📍 Tâm vật:", cx, cy)

            # vẽ
            cv2.rectangle(img, (x1,y1), (x2,y2), (0,255,0), 2)
            cv2.circle(img, (cx,cy), 5, (0,0,255), -1)

    cv2.imshow("Result", img)
    cv2.waitKey(0)


if __name__ == '__main__':
    main()