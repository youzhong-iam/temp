import yaml

def get_webConfig(yaml_file):
    """读取YAML文件内容并转换为字典"""
    try:
        with open(yaml_file, 'r', encoding='gbk') as f:
            # 直接加载YAML内容（本身就是字典格式）
            data = yaml.safe_load(f)
        # 确保返回的是字典（如果文件为空则返回空字典）
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}

