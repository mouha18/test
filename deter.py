import numpy as np
import pandas as pd

# -------------------------
# SETTINGS
# -------------------------
np.random.seed(42)
N = 10000   # number of rows

# -------------------------
# Generate realistic features
# -------------------------

hours_studied = np.clip(np.random.normal(3, 2, N), 0, 10)  # 0–10 hours/day
study_days_per_week = np.random.randint(1, 8, N)           # 1–7 days
past_grades = np.clip(np.random.normal(65, 15, N), 0, 100) # past average grade
attendance = np.clip(np.random.normal(85, 10, N), 40, 100) # percent
sleep_hours = np.clip(np.random.normal(7, 1.5, N), 3, 10)
sleep_quality = np.random.randint(1, 11, N)                # 1–10
stress_level = np.random.randint(1, 11, N)                 # 1–10
motivation_level = np.random.randint(1, 11, N)             # 1–10
participation_score = np.random.randint(0, 101, N)         # 0–100
assignments_completed = np.random.randint(10, 101, N)      # number of assignments
assignment_on_time_rate = np.clip(
    np.random.normal(90, 10, N), 50, 100
)
quiz_score = np.clip(np.random.normal(70, 15, N), 0, 100)
study_environment_quality = np.random.randint(1, 11, N)    # 1–10
distraction_level = np.random.randint(1, 11, N)            # 1–10
exercise_days = np.random.randint(0, 6, N)                 # 0–5 days

# -------------------------
# CLEANING / NORMALIZATION
# -------------------------

# Normalize key continuous variables to 0–1
def normalize(x):
    return (x - x.min()) / (x.max() - x.min())

hours_norm = normalize(hours_studied)
past_norm = normalize(past_grades)
attendance_norm = normalize(attendance)
quiz_norm = normalize(quiz_score)
motivation_norm = normalize(motivation_level)
stress_norm = normalize(stress_level)
sleep_norm = normalize(sleep_hours)
distraction_norm = normalize(distraction_level)

# -------------------------
# DETERMINISTIC TARGET CREATION
# -------------------------

# Weighted formula based on realistic academic contribution
score = (
    (quiz_norm * 0.40) +
    (past_norm * 0.25) +
    (hours_norm * 0.15) +
    (attendance_norm * 0.10) +
    (motivation_norm * 0.05) -
    (stress_norm * 0.03) -
    (distraction_norm * 0.02)
)

# Convert to binary label (deterministic)
threshold = score.mean()
great_score = (score > threshold).astype(int)

# -------------------------
# BUILD THE DATAFRAME
# -------------------------

df = pd.DataFrame({
    "hours_studied": hours_studied,
    "study_days_per_week": study_days_per_week,
    "past_grades": past_grades,
    "attendance": attendance,
    "sleep_hours": sleep_hours,
    "sleep_quality": sleep_quality,
    "stress_level": stress_level,
    "motivation_level": motivation_level,
    "participation_score": participation_score,
    "assignments_completed": assignments_completed,
    "assignment_on_time_rate": assignment_on_time_rate,
    "quiz_score": quiz_score,
    "study_environment_quality": study_environment_quality,
    "distraction_level": distraction_level,
    "exercise_days": exercise_days,
    "great_score": great_score,
})

# -------------------------
# SAVE TO CSV
# -------------------------

df.to_csv("deterministic_student_dataset.csv", index=False)
print("Dataset generated and saved as deterministic_student_dataset.csv")
print(df.head())

