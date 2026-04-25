Word=input("enter word: ")
char=input("enter the character whose occurence needs to be searched: ")
occurencecount=0
for i in Word :
    if i==char :
        occurencecount+=1
print(char,"occures",occurencecount,"times in",Word)
