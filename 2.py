frutas = ["maça", "banana", "uva"]
numeros = [1, 2, 3, 4]

# acessando elementos 
print("Primeira fruta:", frutas[0])
print("Última fruta:", frutas [-1])

# Alterando elementos
frutas[1] = "banana-nanica"
print("Após alterar:", frutas)

# Adicionar elementos
frutas.append("morango")
frutas.insert(1, "pera")
print("Após adicionar:", frutas)

# Removendo elementos
frutas.remove("uva")
ultima = frutas.pop()
print("Após remove 'uva' e pop():, frutas, '|Última removida:", ultima)

# Outras operações úteis
print("Lista original 'numeros':", numeros)
print("Soma dos números:", sum(numeros))
print("Maior número:", max (numeros))
print("Menor número", min (numeros))
numeros.reverse()
print("Reversa:", numeros)
numeros.sort()
print("Ordenada crescente:", numeros)
numeros.sort(reverse=True)
print("Ordenada decrescente:", numeros)

#Alterar sobre lista
for fruta in frutas:
 print("Fruta:", frutas)

#List comprehension (exemplo simples)
quadrados = [n * n for n in [1, 2, 3, 4, 5]]
print("Quadrados:", quadrados)
print(list)