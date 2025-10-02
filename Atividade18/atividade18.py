# Crie um dicionário chamado notas com as chaves: Matemática, Português, História. Atribua valores (notas) e exiba a média.

notas = {
    "Matemática": 7.5,
    "Português": 8.0,
    "História": 6.5
}

media = sum(notas.values()) / len(notas)
print("A média das notas é:", media)