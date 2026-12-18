path = "testing/pi_digits.txt"
path2 = "testing/learning_python.txt"
path3 = "testing/guest.txt"

content = [1,1,2,3,4,5,6,7,8,9,0]

# inp = input("What is your name?")
with open(path3, 'w') as file:
    file.write(str(content))

print(content)