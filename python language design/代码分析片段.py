import os
import shutil
import cv2


# 解密单个视频文件，移除开头的b'\xff\xff\xff'加密字节
def decrypt_video(file_path):
    with open(file_path, 'rb') as f:
        content = f.read()
    if content.startswith(b'\xff\xff\xff'):
        new_content = content[3:]
        with open(file_path, 'wb') as f:
            f.write(new_content)
    else:
        print(f"{file_path} 可能未被加密，或加密方式不符")


# 根据根目录下的文件夹结构创建项目文件夹
def create_project_folders(root_dir):
    project_folders = []
    for item in os.listdir(root_dir):
        item_path = os.path.join(root_dir, item)
        if os.path.isdir(item_path):
            if not os.path.exists(item_path):
                os.makedirs(item_path)
            project_folders.append(item_path)
    return project_folders


# 查找所有配置文件
def find_config_files(root_dir):
    config_files = []
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file.lower().endswith('.info'):
                config_files.append(os.path.join(root, file))
    return config_files


# 将视频文件从配置文件指定路径导入到对应的项目文件夹
def import_videos_to_folders(project_folders, config_files):
    for i, folder in enumerate(project_folders):
        if i < len(config_files):
            with open(config_files[i], 'r', encoding='utf-8') as f:
                lines = f.readlines()
            for line in lines:
                parts = line.strip().split()
                if len(parts) == 2:
                    video_path, video_name = parts
                    shutil.copy2(video_path, os.path.join(folder, video_name))


# 为每个项目文件夹创建包含视频分集信息的info.html文件
def create_info_htmls(project_folders):
    for folder in project_folders:
        html_content = "<html><body><h1>视频分集信息</h1><table border='1'><tr><th>视频名称</th><th>视频长度（帧）</th></tr>"
        for filename in os.listdir(folder):
            if filename.lower().endswith(('.mp4', '.avi', '.mkv')):
                video_path = os.path.join(folder, filename)
                cap = cv2.VideoCapture(video_path)
                frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
                cap.release()
                html_content += f"<tr><td>{filename}</td><td>{frame_count} 帧</td></tr>"
        html_content += "</table></body></html>"
        with open(os.path.join(folder, 'info.html'), 'w', encoding='utf-8') as f:
            f.write(html_content)


# 处理根目录下所有视频相关操作的主函数
def process_all_videos(root_dir):
    project_folders = create_project_folders(root_dir)
    config_files = find_config_files(root_dir)
    import_videos_to_folders(project_folders, config_files)
    for folder in project_folders:
        for filename in os.listdir(folder):
            if filename.lower().endswith(('.mp4', '.avi', '.mkv')):
                file_path = os.path.join(folder, filename)
                decrypt_video(file_path)
    create_info_htmls(project_folders)


if __name__ == "__main__":
    root_directory = input("请输入包含视频文件和配置文件的根目录路径: ")
    if os.path.isdir(root_directory):
        process_all_videos(root_directory)
        print("所有操作完成")
    else:
        print("输入的路径不是有效的目录路径")