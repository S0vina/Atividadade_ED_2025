from fila import fila

novaFila =  fila()

if novaFila.enqueue("Hillan", 20, 'M', False) == 1:
    print(f"Uma nova pessoa chegou a fila")

if novaFila.enqueue("Elanny", 57, 'F', True) == 1:
    print(f"Uma idosa chegou. NOME: Elanny")


print(f"Pessoa Atendida: {novaFila.dequeue().nome}, {novaFila.dequeue().idade}, \
    {novaFila.dequeue().sexo}, {novaFila.dequeue().prioridade}")
    
print(f"Pessoa Atendida: {novaFila.dequeue().nome}, {novaFila.dequeue().idade}, \
    {novaFila.dequeue().sexo}, {novaFila.dequeue().prioridade}")


