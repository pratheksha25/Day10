with open("Day10/file.txt",'r') as f:
    print(f.read())
with open("Day10/file.txt",'r') as f:
    print(f.readline())
with open("Day10/file.txt",'r') as f:
    print(f.readlines())
with open("Day10/file.txt",'r') as f:
    print(f.read())#here it reads till the end 
    print(f.readlines())#the above read ,reads till the end ,so the there will be no line will be left in the file so it prints the empty array
with open("Day10/file.txt",'r') as f:
    print(f.readline())#here it reads oniy the first line
    print(f.readlines())#the above print reads only the first line ,so here it will leave the first line and it will read th entire lines in the file in array format
with open("Day10/file.txt",'r') as f:
    print(f.readlines())