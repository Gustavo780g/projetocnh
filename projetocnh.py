from time import sleep

nome = str(input('Digite seu nome: '))
idade = int(input('Digite sua idade:'))
print('RECEBENDO SUAS INFORMAÇÕES.....')
sleep(5)



print('Olá {}, bem vindo ao programa de CNH'.format(nome))

if(idade >= 18):
    print('{},recebemos suas informações e sua idade de {} anos permite você inciar o processo para tirar sua CNH '.format(nome,idade))

else:
    print('{}, devido a sua idade você não poderá dar inicio ao processo da CNH '.format(nome))
    print('PROGRAMA ENCERRADO...')
    exit()



escolhadacnh = str(input('Qual categoria você deseja A,B,C,D,E,AB? ')).upper()
valor = 0

if(escolhadacnh == 'A'):
    print('CATEGORIA A ESCOLHIDA')
    valor = 1020

    
elif(escolhadacnh == 'B'):
    print('CATEGORIA B ESCOLHIDA')
    valor =+ 1030
    
    
elif(escolhadacnh == 'C'):
    print('CATEGORIA C ESCOLHIDA')
    valor =+ 1010
    
    
elif(escolhadacnh == 'D'):
    print('CATEGORIA D ESCOLHIDA')
    valor =+ 1025

elif(escolhadacnh == 'E'):
    print('CATEGORIA E ESCOLHIDA')
    valor =+ 1040
    
elif(escolhadacnh == 'AB'):
    print('CATEGORIA AB ESCOLHIDA')
    valor =+ 2050

else:
    print('CATEGORIA INVÁLIDA')
    exit()
  
print('CARREGANDO....')
sleep(5)

print('{}, O VALOR TOTAL DA SUA CNH CATEGORIA {} FOI DE {:.2f} '.format(nome,escolhadacnh,valor))
pagamento = str(input('Qual a forma de pagamento? Crédito,Débito,Pix: ')).lower()


if(pagamento == 'pix' ):

    print('Processando pagamento')
    sleep(3)
    print('Pagamento efetuado com sucesso')

elif pagamento in['crédito','credito']:

    print('Processando pagamento')
    sleep(3)
    print('Pagamento efetuado com sucesso')


elif pagamento in['débito','debito']:

    print('Processando pagamento')
    sleep(3)
    print('Pagamento efetuado com sucesso')

else:

    print('OPÇÃO INVÁLIDA')

    




