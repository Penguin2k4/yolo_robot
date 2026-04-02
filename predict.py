import cv2
from ultralytics import YOLO
import serial  # nếu chưa dùng robot thì có thể comment dòng này

def main():
    # ================== LOAD MODEL ==================
    model_path = 'E:\\robot_yolo\\runs\\detect\\runs\\train\\cube_model\\weights\\best.pt'

    try:
        model = YOLO(model_path)
        print("✅ Load model thành công!")
    except Exception as e:
        print("❌ Lỗi load model:", e)
        return

    # ================== SERIAL (ROBOT) ==================
    # Nếu chưa dùng robot thì comment lại
    try:
        ser = serial.Serial('COM3', 9600, timeout=1)
        print("✅ Kết nối Arduino thành công!")
    except:
        ser = None
        print("⚠️ Không kết nối Arduino (vẫn chạy detect bình thường)")

    # ================== CAMERA ==================
    cap = cv2.VideoCapture(1)

    if not cap.isOpened():
        print("❌ Không mở được camera!")
        return

    print("🎥 Camera đang chạy... Nhấn 'q' để thoát")

    # ================== LOOP ==================
    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Không đọc được frame")
            break

        # ================== PREDICT ==================
        results = model.predict(source=frame, conf=0.4, verbose=False)

        annotated_frame = results[0].plot()

        # ================== LẤY TỌA ĐỘ ==================
        if results[0].boxes is not None:
            for i, box in enumerate(results[0].boxes):

                # lấy class (lọc Cube nếu cần)
                cls = int(box.cls[0])

                # nếu chỉ muốn Cube thì bật dòng này
                if cls != 0:
                    continue

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                # tính tâm
                cx = (x1 + x2) // 2
                cy = (y1 + y2) // 2

                print(f"\n📦 Cube {i+1}")
                print(f"📍 Góc 1: ({x1}, {y1})")
                print(f"📍 Góc 2: ({x2}, {y1})")
                print(f"📍 Góc 3: ({x2}, {y2})")
                print(f"📍 Góc 4: ({x1}, {y2})")
                print(f"🎯 Tâm: ({cx}, {cy})")

                # ================== VẼ ==================
                cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), (0,255,0), 2)
                cv2.circle(annotated_frame, (cx, cy), 5, (0,0,255), -1)

                # ================== GỬI ROBOT ==================
                if ser is not None:
                    data = f"{cx},{cy}\n"
                    ser.write(data.encode())

        # ================== HIỂN THỊ ==================
        cv2.imshow("YOLO Robot Detection", annotated_frame)

        # ================== EXIT ==================
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # ================== CLEAN ==================
    cap.release()
    cv2.destroyAllWindows()
    if ser is not None:
        ser.close()

    print("👋 Đã thoát chương trình")

if __name__ == "__main__":
    main()