import argparse
import os
import sys
from pypdf import PdfReader

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def processar_intervalo(entrada, total_paginas):
    """Converte '1-3' ou '2' em uma lista de índices [0, 1, 2]."""
    indices = []
    try:
        if '-' in entrada:
            inicio, fim = map(int, entrada.split('-'))
            # Garante que o intervalo está dentro do que o PDF possui
            inicio = max(1, inicio)
            fim = min(total_paginas, fim)
            indices = list(range(inicio - 1, fim))
        else:
            p = int(entrada)
            if 1 <= p <= total_paginas:
                indices = [p - 1]
        return indices
    except:
        return []

def extrair_texto(caminho_pdf, lista_indices=None):
    if not os.path.exists(caminho_pdf):
        print(f"❌ Erro: Arquivo '{caminho_pdf}' não encontrado.")
        return None
    try:
        reader = PdfReader(caminho_pdf)
        total = len(reader.pages)
        
        # Se não informou páginas, pega todas. Se informou, usa a lista.
        indices = lista_indices if lista_indices is not None else range(total)
        
        texto_final = []
        for i in indices:
            page = reader.pages[i]
            texto_final.append(f"--- Página {i+1} ---\n{page.extract_text() or ''}")
        
        return "\n".join(texto_final).strip()
    except Exception as e:
        print(f"❌ Erro crítico: {e}")
        return None

if __name__ == "__main__":
    limpar_tela()
    print("=== 📄 EXTRATOR INTERATIVO v1.0.0 ===\n")

    input_pdf = input("👉 Nome do arquivo PDF (ex: documento.pdf): ").strip()
    
    # Validação rápida de arquivo
    if not os.path.exists(input_pdf):
        print(f"❌ O arquivo '{input_pdf}' não existe nesta pasta.")
        sys.exit()

    reader = PdfReader(input_pdf)
    total_pags = len(reader.pages)

    print(f"\nO PDF possui {total_pags} páginas.")
    print("[1] Ver todas as páginas")
    print("[2] Escolher intervalo ou página única (ex: 1-3 ou 5)")
    
    escolha = input("\nEscolha uma opção: ")
    
    indices_selecionados = None
    if escolha == "2":
        intervalo = input(f"Digite o intervalo (1 a {total_pags}): ")
        indices_selecionados = processar_intervalo(intervalo, total_pags)

    # Agora o extrator recebe apenas as páginas que você quer!
    conteudo = extrair_texto(input_pdf, indices_selecionados)

    if conteudo:
        limpar_tela()
        print("=== 📖 CONTEÚDO EXTRAÍDO ===\n")
        print(conteudo)
        print("\n" + "="*30)

        quer_salvar = input("\n💾 Deseja salvar esse conteúdo em um arquivo .txt? (s/n): ").lower()
        if quer_salvar == 's':
            nome_saida = input("👉 Nome para o arquivo (ex: extraido.txt): ").strip()
            with open(nome_saida, "w", encoding="utf-8") as f:
                f.write(conteudo)
            print(f"\n✅ Arquivo '{nome_saida}' salvo com sucesso!")