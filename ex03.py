import multiprocessing
import time
import random

distancia: int = 30
salto_max: int = 5

def corrida(sapo):
    percorrido: int = 0
    print(f'O {sapo} entrou na corrida!')

    while percorrido < distancia:
        salto = random.randint(1,salto_max)
        percorrido += salto
        print(f'{sapo} saltou {salto}cm e já percorreu {percorrido}cm.')
        time.sleep(0.3)
    print(f'O {sapo} terminou a corrida!')

def main():
    vet = ["Sapo_1", "Sapo_2", "Sapo_3", "Sapo_4", "Sapo_5"]
    processos = []
    print(f'A corrida começou! Distancia a percorrer: {distancia}cm\n')

    for nome in vet:
        params = multiprocessing.Process(target=corrida, args=(nome,))
        processos.append(params)
        params.start()
    
    for params in processos:
        params.join()
    
    print("\nFim da Corrida!")

if __name__ == '__main__':
    main()