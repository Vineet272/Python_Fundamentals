# file = open(r"d:\Projects\Python Foundation\Chapter9_Files\sample.txt")
# data = file.read()
# file.close()
# print(data)

#writting in file if we open file in write "w" mode it will always delete old data and creates new file if the file didn't exists
# file = open(r"d:\Projects\Python Foundation\Chapter9_Files\sample2.txt", "w")
# str = "i am wrtting this with the file of write mode"
# file.write(str)
# file.close()

# res = file.read()   #as currently the file is opened in "w" mode so we cannot read it, because the file pointer is at the end of the content 
# print(res) #for reading we need the pointer in the start of the content.

# for this we have 
# 1st -> "r+" read + write without deleting old content
# 2nd -> "w+" read + write with deleting old content
# 3rd -> "a+" read + append

# file = open(r"d:\Projects\Python Foundation\Chapter9_Files\sample2.txt", "w+")
# str = "i am wrtting this with the file of write mode"
# file.write(str)

# file.seek(0)   #placing the cursor at start to read the content.
# data = file.read()
# print(data)
# file.close()


file = open(r"d:\Projects\Python Foundation\Chapter9_Files\sample2.txt", "a+")
str = "i am wrtting this with the file of write mode\n"
file.write(str)

file.seek(0)   #placing the cursor at start to read the content.
data = file.read()
print(data)
file.close()


