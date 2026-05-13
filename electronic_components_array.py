# Python program to perform operations on
# an array of electronic components

# Creating the array
components = ["Resistor", "Capacitor", "Inductor", "Diode"]

# Displaying array items
print("Electronic Components:")
print(components)

# Accessing elements using indices
print("\nAccessing Components:")
print("First Component:", components[0])
print("Second Component:", components[1])

# Appending "LED" without using append() function
components = components + ["LED"]

# Displaying updated array
print("\nArray after adding LED:")
print(components)
