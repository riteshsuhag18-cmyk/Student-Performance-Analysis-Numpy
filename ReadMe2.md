# 🧮 Student Grade Analysis System (NumPy)

A Python project utilizing **NumPy** to perform statistical analysis on student exam scores using matrix operations.
This script demonstrates vectorization, boolean masking, and weighted averages—core concepts in Data Science.

## 🛠️ Tech Stack
* **Python**
* **NumPy** (Numerical Computing & Matrix Math)

## 🔍 Key Features
* **Matrix Operations:** Stored student scores in a `(5x3)` NumPy array for efficient processing.
* **Statistical Analysis:** Calculated mean, max, and min to identify top performers and hardest exams.
* **Data Transformation:** Applied conditional logic (`np.where`) to curve grades and add bonus points.
* **Weighted Averages:** Used the Dot Product (`np.dot`) to calculate final grades based on weighted exam importance.
* **Failure Detection:** implemented boolean indexing to instantly flag failing grades (<40).

## 🚀 How to Run
1. Install NumPy:
   ```bash
   pip install numpy