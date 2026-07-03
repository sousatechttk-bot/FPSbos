import os
import sys
import subprocess
import shutil

# Cores para o terminal
VERDE = "\033[1;32m"
AMARELO = "\033[1;33m"
VERMELHO = "\033[1;31m"
RESET = "\033[0m"

def executar_comando(comando, mensagem):
    print(f"{AMARELO}[*] {mensagem}...{RESET}")
    try:
        # Executa o comando ocultando a saída padrão para manter a tela limpa
        subprocess.run(comando, shell=True, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"{VERDE}[+] Sucesso!{RESET}")
    except subprocess.CalledProcessError:
        print(f"{VERMELHO}[-] Falha ao executar: {comando}{RESET}")

def limpar_tela():
    os.system('clear')

def main():
    limpar_tela()
    print(f"{VERDE}========================================")
    print("      OTIMIZADOR TERMUX PERFEITO        ")
    print(f"========================================{RESET}\n")

    # 1. Atualizar e corrigir fontes de pacotes
    executar_comando("pkg update -y", "Atualizando a lista de pacotes (pkg)")
    executar_comando("apt-get update --fix-missing -y", "Corrigindo dependências e pacotes ausentes")

    # 2. Limpeza de Cache de Pacotes
    executar_comando("pkg clean", "Limpando o cache do instalador pkg")
    executar_comando("apt-get autoremove -y", "Removendo pacotes órfãos e desnecessários")
    executar_comando("apt-get clean", "Limpando arquivos de instalação (.deb) baixados")

    # 3. Limpeza de arquivos temporários do Termux
    print(f"{AMARELO}[*] Limpando arquivos temporários e caches internos...{RESET}")
    
    # Caminhos de cache comuns no Termux
    home = os.path.expanduser("~")
    pastas_para_limpar = [
        os.path.join(home, ".cache"),
        "/data/data/com.termux/files/usr/tmp"
    ]

    for pasta in pastas_para_limpar:
        if os.path.exists(pasta):
            try:
                for item in os.listdir(pasta):
                    caminho_item = os.path.join(pasta, item)
                    if os.path.isdir(caminho_item):
                        shutil.rmtree(caminho_item)
                    else:
                        os.remove(caminho_item)
                print(f"{VERDE}[+] Pasta {pasta} limpa.{RESET}")
            except Exception as e:
                print(f"{VERMELHO}[-] Erro ao limpar {pasta}: {e}{RESET}")

    # 4. Otimização de armazenamento (opcional, se tiver permissão)
    if os.path.exists(os.path.join(home, "storage")):
        executar_comando("termux-fix-permissions", "Ajustando permissões de arquivos do Termux")

    print(f"\n{VERDE}========================================")
    print("      OTIMIZAÇÃO CONCLUÍDA COM SUCESSO! ")
    print(f"========================================{RESET}")

if __name__ == "__main__":
    # Garante que o script não quebre por falta de privilégios básicos
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{VERMELHO}[-] Processo cancelado pelo usuário.{RESET}")
        sys.exit(0)
