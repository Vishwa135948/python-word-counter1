with open("sample.txt", "r") as file:
    content = file.read()
content = content.lower().replace(".", "")

words = content.split()
lines = content.split("\n")
characters = len(content)

print("Words:", len(words))
print("Lines:", len(lines))
print("Characters:", characters)
