#usando somente o print
nome = 'ph'
peso = 70
altura = 1.78
print('se seu nome for', nome, 'seu peso for', peso, 'e sua altura for', altura, 'você estará apto para o teste')

#trabalhando com entrada de dados 
nome = input('qual o seu nome? ')
idade = input('qual sua idade?')
peso = input('qual seu peso ?')
print("se seu nome for", nome, "sua idade for", idade, "e seu peso for", peso, "vocêe estará pronto para o teste")

#ex n1 - ler o nome da pessoa e mostrar uma mensagem de boas vindas
a = input('qual seu nome?')
print( 'bom dia senhor', a, 'seja muito bem vindo')

#ex n2 - ler a data do aniversário 
l = input("qual o dia do seu aniversario?")
p = input("qual o mes do seu aniversario?")
m = input("qual o ano do seu aniversario?")
print("você é o herói, parabéns pelo aniversário em ", l,'/',p,'/',m  )

#ex n3 - leer e somar numeros

n1 = input('digite o primeiro numero:')
n2 = input('digite o segundo numero:')
soma = int(n1) + int(n2)
print('a soma entre', n1, 'e', n2, 'é igual a', soma)

#ou 

n1 = int (input('digite o primeiro numero:'))
#input reconhece tudo como strint ou objeto, usamos o int(inteiro) para converter para numero inteiro
#int (numero inteiro)ex: 1,2,3,4,-1
#float(numero com casa decimal) ex: 1.5, 2.5, 3.8, 00.8,-00.18
#bool (verdadeiro ou falso) ex: True, False( primeira letra maiuscula)
#str (cadeia de caracteres) ex: 'ola', "1234", 'True'(entre aspas simples ou duplas)
n2 = input('digite o segundo numero:')
a = n1 + n2
print('a soma entre é ', a)
