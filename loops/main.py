# for loop
for x in range(2018, 2025, 2):
    print(x)
for x in range(2025, 2018, -1):
    print(x)
for x in range(1, 5, 1):
    print("hello")
for x in "pizza":
    print(x)

# reversing a string
string1 = str(input("Please enter you own string:"))
string2 = ''
for x in string1:
    string2 = x + string2
print("The reversed string is", string2)