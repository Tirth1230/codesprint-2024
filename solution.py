# CodeSprint 2024 Winning Solution
# Problem: Arrange characters in input string in alphabetical order (case-insensitive)
# Time Taken: 20 minutes

inp = input("Enter a string: ")
inp = inp.upper()
output = ""

for i in range(65, 91):  # ASCII A-Z
    for ch in inp:
        if ch == chr(i):
            output += ch

print(output)
