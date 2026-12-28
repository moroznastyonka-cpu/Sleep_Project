
import csv
from pathlib import Path


def load_data():
    project_folder = Path(__file__).resolve().parent.parent
    file_path = project_folder / "data" / "source.csv"

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    return rows


if __name__ == "__main__":
    data = load_data()
    print("Количество строк:", len(data))
    print("Названия столбцов:", list(data[0].keys()))
    print("Первая запись:", data[0])
