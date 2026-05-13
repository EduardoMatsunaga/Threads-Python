import multiprocessing
import subprocess
import os

def descobrir_ping(nome_fixo, server):
    if os.name == 'nt':
        comando = ["ping", "-4", "-n", "10", server]
    elif os.name == 'posix':
        comando = ["ping", "-4", "-c", "10", server]
    else:
        return
    
    processo = subprocess.Popen(comando, stdout=subprocess.PIPE, text=True)

    tempo = []
    for linha in processo.stdout:
        linha_limpa = linha.lower()

        if 'tempo=' in linha_limpa or 'time=' in linha_limpa:
            valor = linha_limpa.split('=') [-1]
            valor_str = valor.split('ms') [0].strip().replace(',', '.')
            tempo_valor = float(valor_str)
            tempo.append(tempo_valor)
            print(f'{nome_fixo} - Iteração: {tempo_valor} ms')
    processo.wait()

    if len(tempo) > 0:
        media = sum(tempo) / len(tempo)
        print(f'{nome_fixo} - Média final: {media:.2f} ms')

def main():
    servidor = [
        ("UOL", "www.uol.com.br"),
        ("Terra", "www.terra.com.br"),
        ("Google", "www.google.com.br")
    ]          

    processo = []

    for nome, url in servidor:
        params = multiprocessing.Process(target=descobrir_ping, args=(nome,url))
        processo.append(params)
        params.start()
    
    for params in processo:
        params.join()

if __name__ == '__main__':
    main()