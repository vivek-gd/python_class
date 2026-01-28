import pickle
from cryptography.fernet import Fernet
from student import Student


def log_operation(operation_info, operator):
    """
    简单的操作日志记录函数，目前只是将操作信息打印出来，可根据实际需求替换为写入文件、数据库等更完善的方式。
    """
    print(f"[{operator}] 执行了操作: {operation_info}")


def save_campuses(campuses, file_path):
    """
    将校区数据保存到文件中，使用pickle模块进行序列化保存。
    """
    try:
        with open(file_path, 'wb') as file:
            pickle.dump(campuses, file)
        log_operation(f"成功保存校区数据到 {file_path}", "系统")  # 记录保存操作日志
    except (IOError, pickle.PicklingError) as e:
        print(f"保存校区数据到文件 {file_path} 时出错: {str(e)}")
        log_operation(f"保存校区数据到 {file_path} 失败，错误信息: {str(e)}", "系统")  # 记录失败日志


def load_campuses(file_path):
    """
    从文件读取校区数据，若文件不存在则返回空列表，同时处理其他可能的文件读取异常。
    """
    try:
        with open(file_path, 'rb') as file:
            return pickle.load(file)
        log_operation(f"成功从 {file_path} 读取校区数据", "系统")  # 记录读取成功日志
    except FileNotFoundError:
        print(f"文件 {file_path} 不存在，将返回空列表。")
        log_operation(f"尝试从 {file_path} 读取校区数据，但文件不存在", "系统")  # 记录文件不存在的情况日志
        return []
    except (IOError, pickle.UnpicklingError) as e:
        print(f"读取文件 {file_path} 时出现错误: {str(e)}")
        log_operation(f"从 {file_path} 读取校区数据失败，错误信息: {str(e)}", "系统")  # 记录读取失败日志
        return []


def encrypt_data(data):
    """
    使用cryptography库对数据进行加密，返回加密后的数据和加密密钥。
    """
    key = Fernet.generate_key()
    cipher_suite = Fernet(key)
    encrypted_data = cipher_suite.encrypt(data.encode())
    return encrypted_data, key


def decrypt_data(encrypted_data, key):
    """
    使用给定的密钥对加密数据进行解密，返回解密后的数据。
    """
    cipher_suite = Fernet(key)
    decrypted_data = cipher_suite.decrypt(encrypted_data).decode()
    return decrypted_data


def save_student(student, file_path):
    """
    保存学生信息到文件，对学生电话号码进行加密处理后保存，同时保存对应的密钥以及其他学生基本信息。
    """
    encrypted_phone, key = encrypt_data(student.phone)
    try:
        with open(file_path, 'ab') as file:
            file.write(encrypted_phone + b':' + key + b':' + student.name.encode() + b':' + student.student_id.encode() + b'\n')
        log_operation(f"成功保存学生 {student.name} 的信息到 {file_path}", "系统")  # 记录保存学生信息操作日志
    except (IOError, OSError) as e:
        print(f"保存学生信息到文件 {file_path} 时出错: {str(e)}")
        log_operation(f"保存学生 {student.name} 信息到 {file_path} 失败，错误信息: {str(e)}", "系统")  # 记录保存失败日志


def load_student(file_path):
    """
    从文件读取学生信息并进行解密还原，返回学生对象列表。
    """
    students = []
    try:
        with open(file_path, 'rb') as file:
            for line in file.readlines():
                parts = line.split(b':')
                encrypted_phone = parts[0]
                key = parts[1]
                name = parts[2].decode()
                student_id = parts[3].decode()
                phone = decrypt_data(encrypted_phone, key)
                student = Student(name, phone, student_id, "", None, 0)  # 这里简化初始化其他参数，实际需按业务补充完整
                students.append(student)
        log_operation(f"成功从 {file_path} 读取学生信息", "系统")  # 记录读取学生信息成功日志
    except (IOError, OSError, IndexError) as e:
        print(f"读取学生信息文件 {file_path} 时出错: {str(e)}")
        log_operation(f"从 {file_path} 读取学生信息失败，错误信息: {str(e)}", "系统")  # 记录读取失败日志
    return students