pa = 0
niep = 0
while True:
    inp = int(input())
    if inp == 0:
        break
    elif inp % 2 == 0:
        pa +=1
    else:
        niep +=1
print(pa)
print(niep)