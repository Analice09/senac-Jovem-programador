#1
print("=== Exercício 1 ===")
lista_de_compras = ["maça", "banana", "laranja"]
lista_de_compras.append("uva")
lista_de_compras.insert(2, "morango")
print("Após Adicionar:", lista_de_compras)
#2
print("=== Exercício 2 ===")
lista_de_compras.remove("banana")
print(lista_de_compras)

#3
print("=== Exercício 3 ===")

a = int(input("digite seu primeiro numero:"))
b = int(input("digite seu segundo numero:"))
c = int(input("digite seu terceiro numero:"))
d = int(input("digite seu quarto numero:"))

lista = [a, b, c, d]

lista[2] = lista[0] + lista[1]
print("soma dos numeros é:", lista[2])

#4
print("=== Exercício 4 ===")
notas = [
    float(input("digite a primeira nota:")),
    float(input("digite a segunda nota:")),
    float(input("digite a terceira nota:"))
]
media = sum(notas) / len(notas)
print("média, inicial:", media)
menor = min(notas)
print("menor nota é:", menor)

Nova_nota = (float(input("digite uma nova nota para substituir a menor:")))
indice = notas.index(menor)
notas[indice] = Nova_nota
print(notas)

maior = max(notas)
print("maior nota é:", maior)

#5
print("=== Exercício 5 ===")
fila = ["Ana", "Bruno"]
print("Fila inicial:", fila)

nomes = [
    input("Digite o proximo nome:"),
    input("Digite o proximo nome:")
]
fila.extend(nomes)
print("Fila após adicionar os nomes:", fila)

prioritario = input("Digite o cliente prioritário:")
fila.insert(0, prioritario)
print("Após inserir prioritário:", fila)

atendido = fila.pop(0)
print("Cliente atendido:", atendido)
print("Fila após atendimento:", fila)

#6
print("=== Exercício 6 ===")
aluno = input("digite seu nome:")
print("Olá,", aluno)

idade_aluno = int(input("digite sua idade"))
print("Sua idade é:", idade_aluno)
print(f"Olá, {aluno} sua idade é {idade_aluno}")

#7
print("=== Exercício 7 ===")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

nova_media = (nota1 + nota2) / 2

print("Nova média:", nova_media)
print(f"Olá, {aluno}, sua idade é {idade_aluno} e suas notas seram {notas} com uma media de {nova_media}")

#8
print("=== Exercício 8 ===")
produto = {
    "nome": input("Digite o nome: "),
    "produto": input("Nome do produto: "),
    "preco": 10.5
}
print(produto)

print("Antes:", produto)

produto.pop("desconto", None)

print("Depois:", produto)

#9
print("=== Exercício 9 ===")
n = int(input("Digite um número inteiro: "))
n %= 2
print("Resultado de n %= 2:", n)

if n == 0:
    print("O número é par.")
else:
    print("O número é ímpar.")


#10
print("=== Exercício 10 ===")
estoque = int(input("\nDigite o valor inicial do estoque: "))
vendas = int(input("Digite o total de vendas: "))
estoque -= vendas

reposicao = int(input("Digite o valor de reposição: "))
estoque += reposicao

estoque %= 6
print("Estoque final após operações e %= 6:", estoque)


#11
print("=== Exercício 11 ===")
tempo = int(input("\nDigite o tempo em segundos: "))
minutos = tempo
minutos //= 60

segundos = tempo % 60

print("Minutos inteiros:", minutos)
print("Segundos restantes:", segundos)


#12
print("=== Exercício 12 ===")
distancia = int(input("\nDigite a distância em metros: "))

km = distancia
km //= 1000

metros_restantes = distancia % 1000

print("Quilômetros inteiros:", km)
print("Metros restantes:", metros_restantes)

# 13 - Contar quantas vezes um número aparece
print("=== Exercício 13 ===")
n1 = int(input("Digite o 1º número: "))
n2 = int(input("Digite o 2º número: "))
n3 = int(input("Digite o 3º número: "))
n4 = int(input("Digite o 4º número: "))

tupla = (n1, n2, n3, n4)

num = int(input("Digite um número para contar: "))
print("O número aparece", tupla.count(num), "vez(es)\n")


# 14 - Exibir maior e menor valor
print("=== Exercício 14 ===")
n1 = int(input("Digite o 1º número: "))
n2 = int(input("Digite o 2º número: "))
n3 = int(input("Digite o 3º número: "))
n4 = int(input("Digite o 4º número: "))

tupla = (n1, n2, n3, n4)

print("Maior valor:", max(tupla))
print("Menor valor:", min(tupla), "\n")


# 15 - Dias da semana com tuplas
print("=== Exercício 15 ===")
dias = ("domingo", "segunda", "terça", "quarta", "quinta", "sexta", "sábado")

print("Dias da semana:")
for dia in dias:
    print(dia)
print()


# 16 - Tupla de notas com média
print("=== Exercício 16 ===")
n1 = float(input("Digite a 1ª nota: "))
n2 = float(input("Digite a 2ª nota: "))
n3 = float(input("Digite a 3ª nota: "))

notas = (n1, n2, n3)

media = sum(notas) / len(notas)

print("Notas:", notas)
print("Média:", media, "\n")


# 17 - Organizar valores sem mexer na tupla original
print("=== Exercício 17 ===")
n1 = int(input("Digite o 1º número: "))
n2 = int(input("Digite o 2º número: "))
n3 = int(input("Digite o 3º número: "))
n4 = int(input("Digite o 4º número: "))

tupla = (n1, n2, n3, n4)

ordenada = sorted(tupla)

print("Tupla original:", tupla)
print("Lista ordenada:", ordenada)
print("Tipo da variável ordenada:", type(ordenada))