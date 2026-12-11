
from pathlib import Path
from datetime import datetime
import argparse
import zipfile


# Корневая папка проекта
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Папка для резервных копий
BACKUP_DIR = PROJECT_DIR / "practice5" / "backups"

# Папки и файлы, которые не нужно архивировать
EXCLUDED_DIRS = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    "backups"
}


def should_exclude(path):
    """Проверяет, нужно ли исключить файл из архива."""
    if any(part in EXCLUDED_DIRS for part in path.parts):
        return True

    if path.name == ".env" or path.name.startswith(".env."):
        return True

    if path.suffix == ".pyc":
        return True

    return False


def create_backup(source_dir):
    """Создаёт ZIP-архив выбранной папки проекта."""
    if not source_dir.exists() or not source_dir.is_dir():
        raise FileNotFoundError(
            f"Исходная папка не найдена: {source_dir}"
        )

    BACKUP_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    archive_path = BACKUP_DIR / f"backup_{timestamp}.zip"

    with zipfile.ZipFile(
        archive_path, "w", zipfile.ZIP_DEFLATED
    ) as archive:

        for file_path in source_dir.rglob("*"):
            if file_path.is_file() and not should_exclude(file_path):
                archive.write(
                    file_path,
                    file_path.relative_to(source_dir)
                )

    return archive_path


def main():
    parser = argparse.ArgumentParser(
        description="Создание резервной копии проекта"
    )
    parser.add_argument(
        "source",
        nargs="?",
        default=str(PROJECT_DIR),
        help="Путь к папке для резервного копирования"
    )

    args = parser.parse_args()
    source_dir = Path(args.source)

    try:
        archive_path = create_backup(source_dir)
        print("Резервная копия успешно создана.")
        print(f"Путь к архиву: {archive_path}")

    except (FileNotFoundError, OSError) as error:
        print(f"Ошибка резервного копирования: {error}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
