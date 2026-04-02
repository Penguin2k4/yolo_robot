import os

# Đường dẫn tĩnh tới thư mục ảnh và nhãn (thêm r phía trước để không bị lỗi dấu gạch chéo)
image_dir = r"E:\robot_yolo\dataset\data\images\train"
label_dir = r"E:\robot_yolo\dataset\data\labels\train"

print("--- BẮT ĐẦU KIỂM TRA DỮ LIỆU ---")

if not os.path.exists(image_dir):
    print(f"❌ LỖI 1: Không tìm thấy thư mục chứa ảnh:\n{image_dir}")
elif not os.path.exists(label_dir):
    print(f"❌ LỖI 2: Không tìm thấy thư mục chứa nhãn:\n{label_dir}")
else:
    images = [f for f in os.listdir(image_dir) if f.endswith('.jpg')]
    print(f"✅ Tìm thấy {len(images)} bức ảnh trong thư mục images/train.")
    
    if len(images) > 0:
        # Lấy thử ảnh đầu tiên để dò tìm nhãn
        test_img = images[0]
        expected_label = test_img.replace('.jpg', '.txt')
        expected_path = os.path.join(label_dir, expected_label)
        
        print(f"🔍 Đang tìm thử nhãn cho ảnh: {test_img}")
        print(f"👉 Đường dẫn nhãn cần tìm: {expected_path}")
        
        if os.path.exists(expected_path):
            print("✅ KẾT QUẢ: Mọi thứ hoàn hảo! Tên file ảnh và nhãn đã khớp nhau và nằm đúng chỗ.")
        else:
            print(f"❌ KẾT QUẢ: LỖI NẶNG! Không tìm thấy file nhãn '{expected_label}' trong thư mục labels/train.")
            print("💡 Gợi ý: Bạn chưa copy nhãn vào đúng thư mục này, hoặc tên file ảnh và nhãn đang không giống nhau.")