import json
import os

def recursive_mot_to_coco(root_dir, output_json_path, image_width=2048, image_height=2048, categories=None):
    """
    递归遍历多级目录下的MOT TXT文件，转换为单个COCO JSON格式
    自动根据目录内图片名匹配 frame_id。
    """
    if categories is None:
        categories = [{"id": 1, "name": "person"}, {"id": 2, "name": "car"}]

    coco_data = {
        "images": [],
        "annotations": [],
        "categories": categories
    }

    image_id_map = {}       # {file_name: image_id}
    annotation_id = 1
    image_id_counter = 1

    # 支持的图片扩展名
    img_exts = {".jpg", ".jpeg", ".png"}

    # ✅ 先扫描所有图片文件，建立 frame_id → 图片名 映射
    frame_to_img = {}  # {frame_id(int): file_name(str)}

    for dirpath, _, filenames in os.walk(root_dir):
        # 过滤图片
        img_files = sorted([f for f in filenames if os.path.splitext(f)[1].lower() in img_exts])
        if not img_files:
            continue

        # 根据排序后的文件名顺序生成 frame_id 映射
        for idx, img_name in enumerate(img_files, start=1):
            frame_to_img[idx] = img_name  # 假设第1帧对应第一个图片，以此类推

    # ✅ 再扫描所有 txt 文件
    for dirpath, _, filenames in os.walk(root_dir):
        for filename in filenames:
            if not filename.endswith(".txt"):
                continue
            txt_path = os.path.join(dirpath, filename)

            with open(txt_path, "r") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue

                    parts = line.split(",")
                    frame_id = int(parts[0])
                    track_id = int(parts[1])
                    left = float(parts[2])
                    top = float(parts[3])
                    width = float(parts[4])
                    height = float(parts[5])
                    category_id = int(parts[7])

                    # ✅ 根据 frame_id 获取真实图片名
                    if frame_id not in frame_to_img:
                        print(f"⚠️ 警告：未找到 frame_id={frame_id} 对应的图片，跳过该标注")
                        continue
                    image_name = frame_to_img[frame_id]

                    # ✅ 为每张图片生成唯一 image_id
                    if image_name not in image_id_map:
                        image_id_map[image_name] = image_id_counter
                        image = {
                            "id": image_id_counter,
                            "width": image_width,
                            "height": image_height,
                            "file_name": image_name
                        }
                        coco_data["images"].append(image)
                        image_id_counter += 1

                    image_id = image_id_map[image_name]

                    # ✅ 添加 annotation
                    annotation = {
                        "id": annotation_id,
                        "image_id": image_id,
                        "category_id": category_id,
                        "bbox": [left, top, width, height],
                        "track_id": track_id,
                        "area": width * height,
                        "iscrowd": 0
                    }
                    coco_data["annotations"].append(annotation)
                    annotation_id += 1

    # ✅ 保存结果
    with open(output_json_path, "w") as f:
        json.dump(coco_data, f, indent=2)

    print(f"✅ 递归转换完成！已生成 COCO 格式文件：{output_json_path}")
    print(f"📷 图像数量：{len(coco_data['images'])}")
    print(f"🧾 标注数量：{len(coco_data['annotations'])}")


if __name__ == "__main__":
    mot_txt_directory = "/data/testself/input/real_img/dancetrack0052"
    output_coco_json = "/data/testself/input/real_img/dancetrack0052/dancetrack0052.json"
    recursive_mot_to_coco(mot_txt_directory, output_coco_json)
