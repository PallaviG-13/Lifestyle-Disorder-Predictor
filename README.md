🧠 Lifestyle Disorder Predictor

A Python-based predictive tool that analyses lifestyle habits to estimate the risks of Anxiety, Depression, Stress, and Hypertension.

This project helps users understand how daily routines impact their mental and physical well-being through rule-based scoring, data visualization, and automatic report generation.

📌 Table of Contents

1.	Project Overview

2.	Features

3.	Project Structure

4.	Installation

5.	Usage

6.	Sample Output

7.	JSON Report Format

8.	Future Enhancements

9.	Contributors

10.	License

📘 Project Overview

The Lifestyle Disorder Predictor analyses user-input lifestyle data—such as sleep duration, exercise frequency, diet quality, and stress levels—to evaluate potential mental and physical health risks.

The system produces:

🔹 Risk Levels (Low / Medium / High)

🔹 Bar Chart Visualisation of risk levels

🔹 Auto-generated JSON Report stored for reference


This makes the project useful for wellness tracking, health awareness, and basic lifestyle analysis.

🎯 Features

🧩 User Inputs

The program collects:

•	Name, Age, Gender

•	Sleep hours

•	Daily exercise minutes

•	Diet quality (Poor / Average / Good)

•	Self-rated stress level (1–10)

•	Daily screen time

•	Social interaction frequency

•	Smoking / Alcohol habits


📊 Predictions Provided

The risk calculator outputs:

•	🌀 Anxiety Risk

•	🌧 Depression Risk

•	🔥 Stress Risk

•	❤️ Hypertension Risk

📁 Output Includes:

•	Summary of all predicted risks

•	Matplotlib-generated bar chart

•	Auto-saved JSON report in data/user_data.json

•	Optional text report in the reports/ folder

📁 Project Structure

Lifestyle_Disorder_Predictor/

├── main.py                # Entry point of the project

├── user.py                # User class for handling user inputs

├── risk_calculator.py     # Core rule-based risk calculation logic

├── data/

└── user_data.json     # Stores auto-generated user risk reports

├── reports/

└── sample_report.txt  # Example text report

└── README.md              # Documentation

▶️ Installation

1️⃣ Install Python

Make sure you have Python 3.x installed.

2️⃣ Install required dependencies

pip install matplotlib

▶️ Usage

3️⃣ Run the project

python main.py

4️⃣ Enter user details

The program will prompt a series of lifestyle questions.

After processing, it will:

✔ Display all risk levels

✔ Show a bar chart of risk predictions

✔ Save your report automatically

📈 Sample Output Chart

The script automatically generates a bar chart representing:

•	Anxiety

•	Depression

•	Stress

•	Hypertension

This visualization helps users quickly understand their wellness trends.

🗄 JSON Report Format

Example of an entry stored in data/user_data.json:

{

  "name": "Pallavi",

  "age": 22,

  "sleep_hours": 6,

  "diet": "Average",

  "stress_level": 7,

  "anxiety_risk": "High",

  "depression_risk": "Medium",

  "stress_risk": "High",

  "hypertension_risk": "Medium"

}


🚀 Future Enhancements

Planned improvements include:

•	🤖 Machine Learning model (Logistic Regression / 
Random Forest)

•	🌐 Streamlit Web App

•	📄 PDF report generation

•	🖥 Tkinter GUI dashboard

•	📱 Integration with wearable health data

👩‍💻 Contributors

Pallavi G

Python Developer | Data Analyst

Developer of lifestyle disorder predictor (2025)

📧 Email: prathibhapallavi32@gmail.com

🌐 GitHub: https://github.com/PallaviG-13