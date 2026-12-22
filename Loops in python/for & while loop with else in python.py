##else been exculated means loops doesn't break, it's is finish and python reads the whole loops contain like we normally write and python reads it untile loops get's finish or to the last value then else is exculated.
for i in range(6):
    print(i)
    if i == 4:
        break
else:
    print("sorry i can't ")
    
for x in range(6):
    print("The number is {}".format(x+1) )#this also used format means f-string
else:
    print("okay")
    