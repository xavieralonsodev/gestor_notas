def notamedia():
    sumanotas = 0
    num_alumnos = 0
    num_alumnos = len(alumnos)
    
    for a in alumnos:
        sumanotas += a[1]
        
    print(f'Sumanotas: {sumanotas}')
    print(f'num_alumnos: {num_alumnos}')
    print(round((sumanotas / num_alumnos),2))


alumnos = [
    ["Pepe",7.5],
    ["Antonio",8],
    ["Juan", 9]
]

for a in alumnos:
    print(a)
    
notamedia()
    