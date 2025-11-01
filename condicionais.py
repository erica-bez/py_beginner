açucar = True
sal = False
massa = True
ovo = True
farinha = False
leite = True

if açucar==True:
    print('Bolo necessita de Açucar')
    if sal==False:
        print('Bolo não necessita de sal')
        if massa==True:
            print('a massa é necessario para bolo')
            if ovo==True:
                print('o ovo é importante para o bolo')
            else:
                print('erro: o ovo é necessario para o bolo')
        else:
            print('erro: nessecita massa para fazer o bolo')
    else:
        print('ERRO: não é ingrediente do bolo')
else:
    print('Bolo não necessita de açucar')
