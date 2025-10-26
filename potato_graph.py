import matplotlib.pyplot as plt

# Data
colors = ['Blue', 'Red', 'Orange', 'Yellow', 'Green', 'Clear']
percent_change = [-32.84, 23.70, 0.72, -18.34, -36.90, -34.20]

# Create line graph
plt.figure(figsize=(8,5))
plt.plot(colors, percent_change, marker='o', linestyle='-', color='b')
plt.title('Percent Change in Mass of Potato Cylinders in Different Solutions')
plt.xlabel('Solution Color')
plt.ylabel('Percent Change in Mass (%)')
plt.axhline(0, color='gray', linestyle='--')  # Zero reference line
plt.grid(True)
plt.show()
