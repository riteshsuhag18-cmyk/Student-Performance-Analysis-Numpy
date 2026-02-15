import numpy as np

# 1. SETUP DATA
# Matrix: 5 Students (Rows) x 3 Subjects (Columns)
scores = np.array([
    [91, 86, 90],  # Student 0
    [93, 94, 95],  # Student 1
    [92, 95, 88],  # Student 2
    [34, 76, 99],  # Student 3 (Failed Subject 1)
    [78, 99, 99]   # Student 4
])

print("--- 📊 ORIGINAL SCORES ---")
print(scores)

# 2. CALCULATE STATISTICS
# Average score for each student (Axis 1 = Rows)
student_averages = np.mean(scores, axis=1)
print("\n--- 🧑‍🎓 Student Averages ---")
print(student_averages)

# Best Student (Index of highest average)
best_student_index = np.argmax(student_averages)
print(f"Top Performer: Student #{best_student_index + 1}")

# Average score for each test (Axis 0 = Columns)
test_averages = np.mean(scores, axis=0)
print("\n--- 📝 Test Averages ---")
print(test_averages)

# 3. ADVANCED ANALYSIS
# Find the hardest test (lowest average)
hardest_test = np.argmin(test_averages)
print(f"Hardest Test: Test #{hardest_test + 1}")

# 4. CURVE THE GRADES (Bonus Marks)
# If a student scored < 90 in Test 1, give them 5 bonus marks
# Note: We use .copy() to avoid modifying the original data accidentally
bonus_scores = scores.copy()
bonus_scores[:, 0] = np.where(scores[:, 0] < 90, scores[:, 0] + 5, scores[:, 0])

print("\n--- 🎁 Scores after Bonus (Test 1) ---")
print(bonus_scores)

# 5. FINAL WEIGHTED GRADE
# Formula: 20% Test1 + 30% Test2 + 50% Final Exam
weights = np.array([0.2, 0.3, 0.5])
final_grades = np.dot(scores, weights)

print("\n--- 🏆 Final Weighted Grades ---")
print(final_grades)

# 6. FAILURE CHECK
# Find students who scored < 40 in ANY subject
failed_indices = np.where(scores < 40)
print("\n--- ⚠️ Academic Warnings ---")
print(f"Student #{failed_indices[0][0] + 1} failed Subject #{failed_indices[1][0] + 1}")