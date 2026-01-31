try:
    data = open("data/data.txt", "r")
    # print(data.read())#load all the data at once
    print(data.readline())#load the first line
    # print(data.readline(6))#load first lines to 6th index
    # print(data.readlines())#taking all lines to a list
    # for line in data:
    #     print(line)
    data.close()
except FileNotFoundError as e:
    print(e)

except IOError as e:
    print(e)

#write wipes previous data and write new data
data_write = open("data/data-write.txt", "w") #write can automatically create new files
data_write.write("abc\n")
data_write.write("def\n")
data_write.write("ghi\n")
data_write.close()

data_append = open("data/data-write.txt", "a")
data_append.write("Bob\n")
data_append.writelines(["test\n", "kam\n"])

