import os
import re as r

def listar_imagens(caminho_pasta):

    if not os.path.exists(caminho_pasta):
        print("❌ Caminho inválido!")
        return

    imagens = []

    extensoes_validas = ('.jpg', '.jpeg', '.png')

    for arquivo in os.listdir(caminho_pasta):
        if arquivo.lower().endswith(extensoes_validas):
            imagens.append(arquivo)

    if imagens:
        print("📁 Imagens encontradas:")
        for img in imagens:
            print(f"- {img}")
    else:
        print("⚠️ Nenhuma imagem encontrada na pasta.")

if __name__ == "__main__":
    caminho = r'C:\Users\estagiarioti\Downloads\Alunos sem facial'
    listar_imagens(caminho)