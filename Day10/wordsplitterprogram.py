with open("Day10/file.txt",'r') as f:
    words=f.read()
    words=words.split()
    for i in words:
        print(i)