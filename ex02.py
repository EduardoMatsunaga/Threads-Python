import multiprocessing
import time
import random

def processamento (id, valores):
    total: int = 0
    for valor in valores:
        total += valor
        time.sleep(0.2)
    print(f'Linha ID #{id} - Resultado soma: {total}')

def main():
    processos =[]
    for id in range(4):
        vet = [random.randint(1,100) for _ in range (5)]

        params = multiprocessing.Process(target=processamento, args=(id, vet))
        processos.append(params)
        params.start()
    for params in processos:
        params.join()

if __name__ == '__main__':
    main()