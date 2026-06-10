ADB_SERVER = "127.0.0.1:16384"

def skill_target(n: int = 1):
    """
    返回技能施法目标

    Args:
        n(int):从左往右数第几个人

    Returns:
        返回一对坐标,字符串类型
    """
    match n:
        case 1:
            return "490 580"
        case 2:
            return "960 580"
        case 3:
            return "1430 580"
        case _:
            pass

def exchange_target(n: int = 3):
    """
    返回前排从者在换人界面的坐标

    Args:
        n(int):从左往右数第几个人

    Returns:
        返回一对坐标,字符串类型
    """
    match n:
        case 1:
            return "200 520"
        case 2:
            return "510 520"
        case 3:
            return "820 520"
        case _:
            pass