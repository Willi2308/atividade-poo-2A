# 1️ Criar uma lista de 5 números inteiros e imprimi-la
numeros = [10, 20, 30, 40, 50]
print("Lista inicial:", numeros)

# 2️ Acessar e imprimir o primeiro, o último e o elemento do meio
print("Primeiro elemento:", numeros[0])
print("Elemento do meio:", numeros[len(numeros)//2])
print("ultimo elemento:", numeros[-1])

# 3️ Modificar um elemento da lista e imprimir a lista atualizada
numeros[2] = 35  # alterando o terceiro elemento
print("Lista apos modificacao:", numeros)

# 4️ Pedir ao usuário para inserir um número e adicioná-lo à lista
novo_numero = int(input("Digite um numero para adicionar a lista: "))
numeros.append(novo_numero)
print("Lista apos adicionar um numero:", numeros)

# 5️ Remover um elemento da lista e imprimir a lista atualizada
numeros.remove(20)  # removendo o número 20, por exemplo
print("Lista após remocao:", numeros)