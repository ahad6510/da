
import numpy as np
import matplotlib.pyplot as plt

# Monthly salaries in thousands
salary = [18,20,22,23,25,26,27,28,29,30,
          31,32,33,34,35,35,36,37,38,39,
          40,41,42,43,44,45,46,47,48,49,
          50,51,52,53,54,55,56,58,60,62,
          65,68,70,72,75,80,85,95,120,150]

# Plot histogram
plt.hist(salary, bins=10, edgecolor='black')

plt.xlabel("Salary (Rs. Thousands)")
plt.ylabel("Number of Employees")
plt.title("Distribution of Employee Salaries")
plt.grid(axis='y')

plt.show()

# Calculate mean and median
mean = np.mean(salary)
median = np.median(salary)

print("Mean Salary:", mean)
print("Median Salary:", median)

# Check skewness
if mean > median:
    print("Distribution is Positively Skewed")
elif mean < median:
    print("Distribution is Negatively Skewed")
else:
    print("Distribution is Symmetric")

# Find outliers using IQR
Q1 = np.percentile(salary, 25)
Q3 = np.percentile(salary, 75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = [x for x in salary if x < lower or x > upper]

print("Possible Outliers:", outliers)
