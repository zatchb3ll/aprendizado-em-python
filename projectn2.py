# exn1
print('Olá, Mundo!')

# ou  # type: ignore

msg = 'Olá, Mundo!'
print(msg)

# exn2
n = input('Digite seu nome: ')
print('Seja bem-vindo,', n) 
# ou  podemos usar a formatação onde usaremos ({}) para deixar o campo para nosso input
# # type: ignore
print('Seja bem-vindo, {}!'.format(n))
# ou  fstring (requer python 3.6 ou superior)
# dessa forma podemos colocar diretamente a variável dentro das chaves

