
import matplotlib.pyplot as plt

# Dataset A: Age of 25 employees
ages = [21,22,23,24,25,26,27,28,29,30,
        31,32,33,34,35,36,37,38,39,40,
        41,42,43,44,45]

# Dataset B: Students in departments
departments = ['CSE', 'ECE', 'ME', 'CE', 'EE']
students = [120, 90, 75, 65, 80]

# Create two plots
plt.figure(figsize=(10, 4))

# Histogram
plt.subplot(1, 2, 1)
plt.hist(ages, bins=5, edgecolor='black')
plt.xlabel("Age")
plt.ylabel("Number of Employees")
plt.title("Employee Age Distribution")
plt.grid(axis='y')

# Bar chart
plt.subplot(1, 2, 2)
plt.bar(departments, students, edgecolor='black')
plt.xlabel("Departments")
plt.ylabel("Number of Students")
plt.title("Students in Departments")
plt.grid(axis='y')

plt.tight_layout()
plt.show()
