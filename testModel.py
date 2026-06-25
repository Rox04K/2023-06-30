from model.model import Model

model = Model()

model.creaGrafo('Philadelphia Athletics')
print('Grafo correttamente creato')

nodi, archi = model.getInfo() #Questa formattazione può variare in base all'esempio
print(f'Numero di nodi: {nodi}')
print(f'Numero di archi: {archi}')

print()
best = model.getArchiPesati(1910)
print(f'Dettagli per l\'anno scelto')
for b in best:
    print(f'{b[0]} <-> anno: {b[1]}; peso: {b[2]}')
