temperaturas = [[28, 31, 34, 33],
                [25, 27, 29, 28],
                [32, 35, 36, 34],
                [24, 26, 25, 27]]
maiorRisco = -1
salaRisco = -1
for i in range(len(temperaturas)):
    mediatemp = 0
    risco = 0
    for j in range(len(temperaturas)):
        mediatemp +=  temperaturas[i][j]
        if(temperaturas[i][j] >= 33):
            risco += 1
        if(risco > maiorRisco):
            maiorRisco = risco
            salaRisco = i+1
    mediatemp /= len(temperaturas)
    print(f'Sala: {i+1}\nMédia: {mediatemp}\nRegistros críticos: {risco}\n')
print(f'Sala com maior risco: Sala {salaRisco}')