from random import randint
print('maszynka do liczenia średniej i obliczania ile jest podzielnych przez 5 10 randomowych liczb 1-50')
a = 10
c = 0
s = 0
while a > 0:
    a -= 1
    b = randint(1,50)
    s += b
    print(b)
    if b %5 ==0:
        c +=1
print(f'ilosc liczb podzielnych przez 5 {c}')
print(s/10)