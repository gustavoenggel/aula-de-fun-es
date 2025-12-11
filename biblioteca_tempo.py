import random
import time
from datetime import datetime
print("Sistema Iniciando...")
time.sleep(2)

repetir = "S"
while repetir == "S":   

    sorteio = int(input('Quantos numeros foram vendidos?'))
    numero = random.randint(1,sorteio)
    agora = datetime.now()

    print('Numero gerado:', numero)
    print("Horario:",agora)
    repetir = str(input('Você deseja continuar? \nS/N:'))

