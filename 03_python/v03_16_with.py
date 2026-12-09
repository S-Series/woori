# write    
with open("memo.txt", "w", encoding="utf-8") as f:
    f.write("File System Testing")

# read
with open("memo.txt", "r", encoding="utf-8") as f:
    print(f.read())

# append (read&write)
with open("memo.txt", "a", encoding="utf-8") as f:
    f.write("\nFile Append System Testing")
    print(f.read())
    f.close()
