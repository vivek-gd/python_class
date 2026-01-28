import os
import shutil
import cv2
import json
import configparser
import re
import logging


# 配置日志记录
logging.basicConfig(level = logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


# 从文件名中提取序号
def extract_order_number(file_name):
    match = re.search(r'^(\d{1,2})', file_name)
    if match:
        num = match.group(1)
        order_num = int(num.zfill(2))
        logging.info(f"从文件名 {file_name} 中提取到序号: {order_num}")
        return order_num
    logging.info(f"文件名 {file_name} 未匹配到序号，设为无穷大")
    return float('inf')


# 解密单个视频文件，移除开头的b'\xff\xff\xff'加密字节，并保存为新文件
def decrypt_video(file_path):
    new_file_path = os.path.splitext(file_path)[0] + '_decrypted' + os.path.splitext(file_path)[1]
    try:
        with open(file_path, 'rb') as f:
            content = f.read()
        if content.startswith(b'\xff\xff\xff'):
            new_content = content[3:]
            with open(new_file_path, 'wb') as f:
                f.write(new_content)
        else:
            shutil.copy2(file_path, new_file_path)
            logging.info(f"{file_path} 可能未被加密，或加密方式不符，直接复制。")
        return new_file_path
    except Exception as e:
        logging.error(f"解密视频文件 {file_path} 时出错: {e}")
        return None


# 查找所有配置文件
def find_config_files(root_dir):
    config_files = []
    try:
        for root, dirs, files in os.walk(root_dir):
            for file in files:
                if file.lower().endswith('.info'):
                    config_files.append(os.path.join(root, file))
        return config_files
    except Exception as e:
        logging.error(f"查找配置文件时出错: {e}")
        return []


# 获取视频信息
def get_video_info(video_path, config_file_path=None):
    try:
        if config_file_path and os.path.exists(config_file_path):
            with open(config_file_path, 'r', encoding='utf - 8') as f:
                data = json.load(f)
                total_time = data.get('TotalTime')
                if total_time is not None:
                    parts = total_time.split(':')
                    if len(parts) == 3:
                        minutes = int(parts[1])
                        seconds = int(float(parts[2]))
                        duration_str = f"{minutes:02d}:{seconds:02d}"
                        file_size = os.path.getsize(video_path)
                        return duration_str, file_size
                    else:
                        logging.warning(f"在 {config_file_path} 中，TotalTime格式不正确: {total_time}")
        cap = cv2.VideoCapture(video_path)
        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        file_size = os.path.getsize(video_path)
        if fps <= 0:
            duration_seconds = 0
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                duration_seconds += 1 / 25  # 假设默认帧率为25
        else:
            duration_seconds = frame_count / fps
        duration_str = f"{int(duration_seconds // 60):02d}:{int(duration_seconds % 60):02d}"
        cap.release()
        return duration_str, file_size
    except cv2.error as e:
        logging.error(f"获取视频 {video_path} 信息时出错: {e}")
        return "无法获取", "无法获取"


# 为新文件夹创建包含视频分集信息的info.html文件
def create_info_html(new_folder_path, video_info_list):
    html_content = "<html><body><h1>视频分集信息</h1><table border='1'><tr><th>视频名称</th><th>视频时长</th><th>文件大小（字节）</th></tr>"
    for video_name, video_path in video_info_list:
        video_dir = os.path.dirname(video_path)
        info_files = [f for f in os.listdir(video_dir) if f.lower().endswith('.info')]
        if not info_files:
            logging.warning(f"在 {video_dir} 中未找到info文件")
            config_file_path = None
        else:
            config_file_path = os.path.join(video_dir, info_files[0])
        duration_str, file_size = get_video_info(video_path, config_file_path)
        html_content += f"<tr><td>{video_name}</td><td>{duration_str}</td><td>{file_size} 字节</td></tr>"
    html_content += "</table></body></html>"
    try:
        with open(os.path.join(new_folder_path, 'info.html'), 'w', encoding='utf - 8') as f:
            f.write(html_content)
    except Exception as e:
        logging.error(f"创建info.html文件时出错: {e}")


# 创建新文件夹并导入视频
def create_new_folder_and_import_videos(root_dir):
    desktop_ini_path = os.path.join(root_dir, 'desktop.ini')
    if not os.path.exists(desktop_ini_path):
        logging.info('desktop.ini 文件不存在')
        return

    try:
        config = configparser.ConfigParser()
        # 尝试utf - 8编码
        config.read(desktop_ini_path, encoding='utf - 8')
    except UnicodeDecodeError:
        # 如果utf - 8编码失败，尝试gbk编码
        try:
            config.read(desktop_ini_path, encoding='gbk')
        except Exception as e:
            logging.error(f"读取desktop.ini文件时出错: {e}")
            return

    if '.ShellClassInfo' in config:
        new_folder_name = config['.ShellClassInfo'].get('InfoTip', 'default_folder_name')
        new_folder_path = os.path.join(root_dir, new_folder_name)
        if not os.path.exists(new_folder_path):
            try:
                os.makedirs(new_folder_path)
                logging.info(f"新文件夹已创建，地址为: {new_folder_path}")
            except Exception as e:
                logging.error(f"创建新文件夹时出错: {e}")
                return

        config_files = find_config_files(root_dir)
        info_list = []
        for config_file in config_files:
            with open(config_file, 'r', encoding='utf - 8') as f:
                try:
                    data = json.load(f)
                    video_name = data.get('PartName')
                    video_dir = os.path.dirname(config_file)
                    folder_name = os.path.basename(video_dir)
                    base_name = os.path.splitext(os.path.basename(config_file))[0]
                    video_file_name = f"{base_name}_{folder_name}_0.mp4"
                    video_path = os.path.join(video_dir, video_file_name)
                    if not os.path.isfile(video_path):
                        logging.info(f"未找到与 {config_file} 对应的视频文件")
                        continue
                    # 提取文件夹序号
                    folder_order_num = extract_order_number(folder_name)
                    info_list.append((folder_order_num, video_name, video_path))
                except json.JSONDecodeError as e:
                    logging.error(f"解析JSON文件 {config_file} 出错: {e}")

        logging.info(f"排序前的info_list: {info_list}")
        info_list.sort(key = lambda x: x[0])
        logging.info(f"排序后的info_list: {info_list}")
        video_info_list = [(item[1], item[2]) for item in info_list]

        for video_name, video_path in video_info_list:
            decrypted_video_path = decrypt_video(video_path)
            if decrypted_video_path:
                file_extension = os.path.splitext(decrypted_video_path)[1]
                new_video_name = video_name + file_extension
                new_video_path = os.path.join(new_folder_path, new_video_name)
                try:
                    shutil.move(decrypted_video_path, new_video_path)
                except Exception as e:
                    logging.error(f"移动视频文件 {decrypted_video_path} 到 {new_video_path} 时出错: {e}")

        create_info_html(new_folder_path, video_info_list)


if __name__ == "__main__":
    root_directory = input("请输入包含视频文件和配置文件的根目录路径: ")
    if os.path.isdir(root_directory):
        create_new_folder_and_import_videos(root_directory)
        print("所有操作完成")
    else:
        print("输入的路径不是有效的目录路径")