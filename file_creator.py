name = input("What's your name?")
color = input("What's your favorite color?")
with open('example.txt', 'w') as file:
    file.write(f"{name} created this file")
with open('example.txt', 'w') as file:
    file.write(f"{color} created this file")