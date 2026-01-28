from enum import Enum


class PermissionLevel(Enum):
    """
    权限级别枚举类，定义了不同的权限级别，包括只读、有限修改、完全控制。
    """
    READ_ONLY = 1
    LIMITED_MODIFY = 2
    FULL_CONTROL = 3


class Administrator:
    """
    管理员类，包含管理员姓名和权限级别信息，以及判断是否有权限执行特定操作的方法。
    """
    def __init__(self, name, permission_level):
        self.name = name
        self.permission_level = permission_level

    def can_perform_operation(self, required_level):
        return self.permission_level.value >= required_level.value