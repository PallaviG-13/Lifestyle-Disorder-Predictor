from user import User
from risk_calculator import RiskCalculator
import json
import os
import matplotlib.pyplot as plt  # Added for visualization

# Save report to JSON
def save_report(data):
    folder = "data"
    file_path = os.path.join(folder, "user_data.json")

    if not os.path.exists(folder):
        os.makedirs(folder)

    if not os.path.exists(file_path):
        with open(file_path, "w") as f:
            json.dump([], f)

    with open(file_path, "r") as f:
        old_data = json.load(f)

    old_data.append(data)

    with open(file_path, "w") as f:
        json.dump(old_data, f, indent=4)


print("----- Mental & Physical Health Predictor -----")

# Take user input
name = input("Enter your name: ")
age = int(input("Enter your age: "))
gender = input("Gender (Male/Female): ")

sleep = int(input("How many hours do you sleep daily?: "))
exercise = int(input("How many minutes do you exercise daily?: "))
diet = input("Diet (healthy/unhealthy): ")

stress_level = int(input("Your stress level (1-10): "))
screen_time = int(input("How many hours is your screen time?: "))

social_interaction = int(input("How many days per week do you interact with friends/family?: "))

smoking = input("Do you smoke? (yes/no): ")
alcohol = input("Do you drink alcohol? (yes/no): ")

# Create User object
user = User(name, age, gender, sleep, exercise, diet, stress_level, screen_time, social_interaction, smoking, alcohol)

# Calculate risks
calculator = RiskCalculator(user)
report = calculator.calculate_risks()

# Print report
print("\n----- Your Mental & Physical Health Risk Report -----")
for disorder, level in report.items():
    print(f"{disorder}: {level}")

# Save report
data_to_save = {
    "name": name,
    "age": age,
    "gender": gender,
    "sleep": sleep,
    "exercise": exercise,
    "diet": diet,
    "stress_level": stress_level,
    "screen_time": screen_time,
    "social_interaction": social_interaction,
    "smoking": smoking,
    "alcohol": alcohol,
    "report": report
}

save_report(data_to_save)
print("\nYour report is saved successfully in data/user_data.json!")

# -----------------------------
# Matplotlib Visualization
# -----------------------------
disorders = list(report.keys())
levels = []

# Convert Low/Medium/High to numbers for plotting
level_map = {'Low': 1, 'Medium': 2, 'High': 3}
for d in disorders:
    levels.append(level_map[report[d]])

colors = ['green' if l==1 else 'orange' if l==2 else 'red' for l in levels]

plt.bar(disorders, levels, color=colors)
plt.ylim(0, 4)
plt.yticks([1,2,3], ['Low','Medium','High'])
plt.title(f"{name}'s Mental & Physical Health Risk Levels")
plt.show()
