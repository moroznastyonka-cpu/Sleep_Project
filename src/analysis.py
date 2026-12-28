
from collections import defaultdict
from datetime import datetime
from pathlib import Path

from load_data import load_data



def calculate_average(values):
    return sum(values) / len(values)



def calculate_by_category(data, category_column, number_column):
    totals = defaultdict(float)

    for row in data:
        category = row[category_column]
        number = float(row[number_column])
        totals[category] += number

    return totals



def calculate_by_month(data):
    months = defaultdict(list)

    for row in data:
        date = datetime.strptime(row["Date"], "%Y-%m-%d")
        month = date.strftime("%Y-%m")
        hours = float(row["Total Sleep Hours"])
        months[month].append(hours)

    result = {}

    for month, values in months.items():
        result[month] = calculate_average(values)

    return result



def compare_gender(data):
    groups = defaultdict(list)

    for row in data:
        gender = row["Gender"]
        hours = float(row["Total Sleep Hours"])
        groups[gender].append(hours)

    result = {}

    for gender, values in groups.items():
        result[gender] = calculate_average(values)

    return result



def calculate_productivity_per_hour(data):
    values = []

    for row in data:
        sleep = float(row["Total Sleep Hours"])
        productivity = float(row["Productivity Score"])
        values.append(productivity / sleep)

    return calculate_average(values)



def main():
    data = load_data()

    sleep_values = [
        float(row["Total Sleep Hours"]) for row in data
    ]

    print("Количество строк:", len(data))

    average_sleep = calculate_average(sleep_values)
    print("Средняя продолжительность сна:", round(average_sleep, 2))

    gender_productivity = calculate_by_category(
        data, "Gender", "Productivity Score"
    )

    best_gender = max(gender_productivity, key=gender_productivity.get)
    print("Группа с наибольшей суммой продуктивности:", best_gender)

    monthly_sleep = calculate_by_month(data)
    print("\nСредний сон по месяцам:")

    for month, value in sorted(monthly_sleep.items()):
        print(month, "—", round(value, 2), "часа")

    gender_sleep = compare_gender(data)
    print("\nСравнение сна по полу:")

    for gender, value in sorted(gender_sleep.items()):
        print(gender, "—", round(value, 2), "часа")

    productivity_per_hour = calculate_productivity_per_hour(data)
    print(
        "\nСредняя продуктивность на один час сна:",
        round(productivity_per_hour, 2)
    )

    # Сохраняем результаты в answers.txt
    project_folder = Path(__file__).resolve().parent.parent
    results_folder = project_folder / "results"
    results_folder.mkdir(exist_ok=True)

    answers_path = results_folder / "answers.txt"

    with open(answers_path, "w", encoding="utf-8") as file:
        file.write(f"Строк в файле: {len(data)}\n")
        file.write(f"Средняя продолжительность сна: {average_sleep:.2f} часа\n")
        file.write(f"Группа с наибольшей суммой продуктивности: {best_gender}\n")

        file.write("\nСредний сон по месяцам:\n")
        for month, value in sorted(monthly_sleep.items()):
            file.write(f"{month}: {value:.2f} часа\n")

        file.write("\nСредний сон по полу:\n")
        for gender, value in sorted(gender_sleep.items()):
            file.write(f"{gender}: {value:.2f} часа\n")

        file.write(
            f"\nСредняя продуктивность на один час сна: "
            f"{productivity_per_hour:.2f}\n"
        )

    print("\nРезультаты сохранены в results/answers.txt")


if __name__ == "__main__":
    main()
