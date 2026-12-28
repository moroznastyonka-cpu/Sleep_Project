import numpy as np
from load_data import load_data


data = load_data()


sleep_hours = np.array([
    float(row["Total Sleep Hours"]) for row in data
])


stress_levels = np.array([
    float(row["Stress Level"]) for row in data
])


productivity = np.array([
    float(row["Productivity Score"]) for row in data
])

print("Средняя продолжительность сна:", round(np.mean(sleep_hours), 2))
print("Минимальная продолжительность сна:", np.min(sleep_hours))
print("Максимальная продолжительность сна:", np.max(sleep_hours))

print("Средний уровень стресса:", round(np.mean(stress_levels), 2))
print("Средняя продуктивность:", round(np.mean(productivity), 2))

print(
    "Связь сна и продуктивности:",
    round(np.corrcoef(sleep_hours, productivity)[0, 1], 3))