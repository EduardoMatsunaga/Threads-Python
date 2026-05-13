import multiprocessing
import time

def processamento (id):
    time.sleep(0.5)
    print(f'Thread #{id}')

def main():
    i: int = 0
    processo: int = []
    for i in range(6):
        params = multiprocessing.Process(target=processamento, args=(i,))
        processo.append(params)
        params.start()
    
    for params in processo:
        params.join()

if __name__ == '__main__':
    main()