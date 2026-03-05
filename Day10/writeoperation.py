f=open("Day10/newyearwish.txt",'w')#even if the file is not created ,it creates the new file
f.write("hi everyone,\nhappy new year\nhello")
f.close()
f=open("Day10/newyearwish.txt",'w')
f.writelines(["hi everyone,\nhappy new year\nhello\nStudents\n12"])
f.close()