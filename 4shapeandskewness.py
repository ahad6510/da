
import numpy as np
import matplotlib.pyplot as plt

# Marks of 40 students
marks = [32,38,41,45,47,49,51,52,53,54,
         55,56,57,58,59,60,61,62,63,64,
         65,66,67,68,69,70,71,72,73,74,
         75,76,77,78,79,81,84,88,92,97]

# Plot histogram
plt.hist(marks, bins=8, edgecolor='black')

plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.title("Distribution of Examination Scores")
plt.grid(axis='y')

plt.show()

# Calculate mean and median
mean = np.mean(marks)
median = np.median(marks)

print("Mean:", mean)
print("Median:", median)

# Check skewness
if mean > median:
    print("Distribution is Positively Skewed")
elif mean < median:
    print("Distribution is Negatively Skewed")
else:
    print("Distribution is Approximately Symmetric")

# Find possible unusual observations
print("Minimum Marks:", min(marks))
print("Maximum Marks:", max(marks))
