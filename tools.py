# tools.py

from pathlib import Path
import shutil

from config import CATEGORIES


def scan_folder(folder_path):
    """扫描指定文件夹，只扫描第一层"""

    folder = Path(folder_path).resolve()

    if not folder.is_dir():
        raise ValueError("目标文件夹不存在")

    files = []

    for file in folder.iterdir():

        # 跳过隐藏文件和符号链接
        if file.name.startswith(".") or file.is_symlink():
            continue

        if file.is_file():
            files.append({
                "name": file.name,
                "extension": file.suffix.lower(),
                "size": file.stat().st_size
            })

    return files


def move_file(folder_path, filename, category):
    """将文件移动至指定分类目录"""

    root = Path(folder_path).resolve()

    # 限制目标分类
    if category not in CATEGORIES:
        raise ValueError("不允许的文件分类")

    # 限制文件名，避免跨目录操作
    if Path(filename).name != filename:
        raise ValueError("非法文件名")

    source = root / filename
    target_folder = root / category

    if source.is_symlink() or not source.is_file():
        raise ValueError("文件不存在或为符号链接")

    if target_folder.is_symlink():
        raise ValueError("目标目录不能是符号链接")

    if target_folder.resolve().parent != root:
        raise ValueError("目标目录超出允许范围")

    target_folder.mkdir(exist_ok=True)

    destination = target_folder / filename

    # 禁止覆盖已有文件
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(
            f"目标文件已存在：{destination}"
        )

    shutil.move(str(source), str(destination))

    return {
        "source": str(source),
        "destination": str(destination),
        "status": "success"
    }
