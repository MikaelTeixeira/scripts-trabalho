import os
import shutil


def obter_arquivos_pasta(caminho_pasta):
    if not os.path.isdir(caminho_pasta):
        print("❌ Caminho inválido ou não é uma pasta.")
        return []
    return os.listdir(caminho_pasta)


def garantir_pasta_destino(caminho_pasta_original, nome_pasta_destino):
    pasta_pai = os.path.dirname(caminho_pasta_original)
    caminho_destino = os.path.join(pasta_pai, nome_pasta_destino)

    os.makedirs(caminho_destino, exist_ok=True)
    return caminho_destino


def copiar_arquivos_com_prefixo(lista_nomes, arquivos_pasta, caminho_origem, caminho_destino, prefixo):
    arquivos_processados = 0
    nomes_encontrados = set()

    for nome in lista_nomes:
        nome_comparacao = nome.strip().lower()

        for arquivo in arquivos_pasta:
            caminho_arquivo_origem = os.path.join(caminho_origem, arquivo)

            if not os.path.isfile(caminho_arquivo_origem):
                continue

            nome_sem_ext, extensao = os.path.splitext(arquivo)

            if nome_sem_ext.lower().startswith(nome_comparacao):
                novo_nome = f"{prefixo}{arquivo}"
                caminho_arquivo_destino = os.path.join(caminho_destino, novo_nome)

                if os.path.exists(caminho_arquivo_destino):
                    print(f"⚠️ Já existe no destino, pulando: {novo_nome}")
                    nomes_encontrados.add(nome)
                    continue

                shutil.copy2(caminho_arquivo_origem, caminho_arquivo_destino)
                print(f"✅ Copiado: {arquivo} -> {novo_nome}")
                arquivos_processados += 1
                nomes_encontrados.add(nome)
                break

    print("\n=== RESUMO ===")
    print(f"Arquivos copiados: {arquivos_processados}")

    nao_encontrados = [nome for nome in lista_nomes if nome not in nomes_encontrados]
    if nao_encontrados:
        print("\nNomes não encontrados na pasta original:")
        for nome in nao_encontrados:
            print(f"- {nome}")


def main():
    print("=== COPIADOR COM PREFIXO ===")

    texto = input("Cole os nomes separados por vírgula:\n> ").strip()
    lista_nomes = [item.strip() for item in texto.split(",") if item.strip()]

    caminho_origem = r'C:\Users\estagiarioti\Downloads\Alunos sem facial'

    arquivos_pasta = obter_arquivos_pasta(caminho_origem)
    if not arquivos_pasta:
        return

    print("\nEscolha uma opção:")
    print("1 - Adicionar prefixo 'ok-'")
    print("2 - Adicionar prefixo personalizado")
    opcao = input("> ").strip()

    if opcao == "1":
        prefixo = "ok-"
    elif opcao == "2":
        prefixo = input("Digite o prefixo desejado:\n> ").strip()
    else:
        print("❌ Opção inválida.")
        return

    nome_pasta_destino = input(
        "\nDigite o nome da pasta irmã de destino (ex: aprovados):\n> "
    ).strip()

    if not nome_pasta_destino:
        print("❌ Nome da pasta de destino inválido.")
        return

    caminho_destino = garantir_pasta_destino(caminho_origem, nome_pasta_destino)

    print(f"\n📂 Pasta de origem: {caminho_origem}")
    print(f"📂 Pasta de destino: {caminho_destino}\n")

    copiar_arquivos_com_prefixo(
        lista_nomes=lista_nomes,
        arquivos_pasta=arquivos_pasta,
        caminho_origem=caminho_origem,
        caminho_destino=caminho_destino,
        prefixo=prefixo
    )


if __name__ == "__main__":
    main()