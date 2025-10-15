saldo = 10000
print(saldo)
print('1 wpłata 2 wypłata 0 koniec ')
while True:
    inp = int(input())
    if inp == 0:
        break
    elif inp == 2:
        print(f'saldo = {saldo}')
        saldo += float(input())
        print(saldo)
    elif inp == 1:
        print(saldo)
        inp = float(input)
        if inp > saldo:
            print('ni masz kasy')
        else:
            saldo -= inp
