
def conteo_parte2(dial: int, direccion: str, pasos: int) -> int:
    s = dial % 100
    p = pasos

    if p <= 0:
        return 0
    
    if direccion == "R":
        i0 = (100 - s) % 100
    else:
        i0 = s % 100
    
    if i0 == 0:
        i0 = 100
    
    if i0 > p:
        return 0
    
    return 1 + (p - i0) // 100

with open("input.txt", "r") as file:
    data = []
    for line in file:
        direccion = line[0]
        pasos = int(line[1:])
        data.append((direccion, pasos))

dial = 50
parte1 = 0
parte2 = 0

for direccion, pasos in data:

    # Logica para parte 2
    parte2 += conteo_parte2(dial, direccion, pasos)

    if direccion == "R":
        dial = (dial + pasos) % 100
    else:
        dial = (dial - pasos) % 100
    
    if dial == 0:
        parte1 += 1

print("Parte 1:", parte1)
print("Parte 2:", parte2)