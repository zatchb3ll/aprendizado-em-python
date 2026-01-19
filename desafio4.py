#exibir o maximo numero de informações da insersão
n = input("Digite um número inteiro: ")
print('do tipo', type(n))
print('é numerico?', n.isnumeric())
print('é numero?', n.isalnum())
print('é identificador?', n.isidentifier())
print('é maiusculo?', n.isupper())