with open("text.txt" , "w") as f:
    f.write("first line\nsecond line")

with open("text.txt","a") as f:
    f.write("  2\n")

with open("text.txt","r") as g:
    contents=g.read()

print(contents)
print(contents.strip()) #removes whitespaces and nextline from the end
print(contents.strip())
