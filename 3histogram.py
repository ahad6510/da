
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Marks of 30 students
marks = [45,52,67,71,55,48,62,73,81,59,
         66,74,88,91,53,69,77,84,61,58,
         72,65,49,56,63,78,86,92,70,68]

# Store data using Pandas
data = pd.DataFrame(marks, columns=['Marks'])

# Define class intervals
bins = [40, 50, 60, 70, 80, 90, 100]

# Plot histogram
plt.hist(data['Marks'], bins=bins, edgecolor='black')

plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.title("Distribution of Students' Examination Marks")
plt.xticks(bins)
plt.grid(axis='y')

plt.show()

# Calculate frequency
frequency, edges = np.histogram(marks, bins=bins)

print("Class Intervals and Frequency:")

for i in range(len(frequency)):
    print(edges[i], "-", edges[i+1]-1, ":", frequency[i])
    
print("Maximum students:", edges[np.argmax(frequency)],
      "-", edges[np.argmax(frequency)+1]-1)

print("Minimum students:", edges[np.argmin(frequency)],
      "-", edges[np.argmin(frequency)+1]-1)

# Check the shape of the distribution
mean = data['Marks'].mean()
median = data['Marks'].median()

print("Mean:", round(mean, 2))
print("Median:", median)

if abs(mean - median) <= 1:
    print("The distribution is approximately symmetric.")
elif mean > median:
    print("The distribution is right (positively) skewed.")
else:
    print("The distribution is left (negatively) skewed.")