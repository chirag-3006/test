sentence = "Python is easy and Python is powerful"

words = sentence.lower().split()

frequency = {}

for word in words:
    if word in frequency:
        frequency