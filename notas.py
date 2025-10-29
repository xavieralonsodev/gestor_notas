def aprobados():
    for a in alumnos:
        if a[1]>=5:
            print(f'{a[0]} ha aprobado')


def notamedia():
    sumanotas = 0
    num_alumnos = 0
    num_alumnos = len(alumnos)
    
    for a in alumnos:
        sumanotas += a[1]
    
    print(f'La nota media es: {round((sumanotas / num_alumnos),2)}')


alumnos = [
    ["Pepe",7.5],
    ["Antonio",8],
    ["Juan", 9]
]

for a in alumnos:
    print(a)
    
notamedia()
aprobados()
    