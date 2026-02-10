
print("CALCULADORA BÁSICA")

pergunta = 0
numeros = 0

def funcao_de_soma(): 
    qtd = int(input("Quantos números deseja somar? "))
    s = 0 
    for c in range(qtd):
        n = int(input("Digite um valor: "))
        s += n 
    
    print('Total da soma: ', s)
    return s


def funcao_de_subtracao():
    qtd = int(input("Quantos números deseja subtrair? "))
    s = 0
    for c in range(qtd):
        n = int(input("Digite um valor: "))
        
        if c ==0:
            s = n
        else:
            s -= n
        
    print('Total da subtração:', s)
    return s


def funcao_de_multiplicacao():
    qtd = int(input("Quantos números deseja multiplicar? "))
    m =1
    for c in range(qtd):
        n = int(input("Digite um valor: "))
        m *= n
    print('Total da multiplicação: ', m)
    return m


def funcao_de_divisao():
    qtd = int(input("Quantos números deseja dividr?"))
    d = 0
    for c in range(qtd):
        n = int(input("Digite um valor: "))
        if c ==0:
             d = n
        else:
            d/= n
    print('O toal da divisão:', d)
    return d
  
        

while pergunta !=5:
    print('=' * 10)
    print('''Selecione a operação que deseja:
[1] Multiplicação (*)
[2] Subtração (-)
[3] Soma (+)
[4] Divisão(/)
[5] Sair do programa
''')
    print('=' * 10)
    pergunta = int(input("Qual é a sua opção?"))   

    if pergunta ==1:
        funcao_de_multiplicacao()
    elif pergunta ==2:
        funcao_de_subtracao()
    elif pergunta ==3:
        funcao_de_soma()
    elif pergunta == 4:
        funcao_de_divisao()  
    elif pergunta ==5 : 
        print("Finalizando...")
    else:   
          print("Opção inválida. Tente novamente")

   
