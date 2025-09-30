file = open('smaple.txt','r')
print("\n Read in parts\n")
print(file.read(8))
file.close()

file = open('smaple.txt','r')
print("Reading first line")
print(file.readline())
file.close()

file = open('smaple.txt','r')
print("Reading multiple lines...")
print(file.readline())
print(file.readline())
print(file.readline())
file.close()

file = open('smaple.txt','r')
print("Looping through lines")
for line in file:
    print(line)
file.close()


