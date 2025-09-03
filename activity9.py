#Activity #1:
word = input("Write your word: ")
char = input("Enter a character: ")
rw = 0
for i in word:
    if i == char:
        rw = rw + 1
    else:
        rw = rw

print(char,"in",word,"is repeated",rw,"times")

#Activity #2:
rn = int(input("Enter the range of numbers"))

