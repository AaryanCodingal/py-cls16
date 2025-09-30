file1 = open('smaple.txt', 'r')
file2 = open('sample.txt', 'w')

for line in file1.readlines():

    if (line.startswith("dog")):
        print(line)

        file2.write(line)

file2.close()
file1.close()

