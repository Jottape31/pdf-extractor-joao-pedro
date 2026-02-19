import argparse
import os
import sys
from pypdf import PdfReader

def limpar_tela():
    """Limpa o terminal de acordo com o sistema operacional."""
    # 'nt' é Windows, 'posix' é Linux/Mac
    os.system('cls' if os.name == 'nt' else 'clear')

def validar_paginas(string_paginas, total_paginas):
    indices = set()
    try:
        partes = string_paginas.split(',')
        for parte in partes:
            if '-' in parte:
                inicio, fim = map(int, parte.split('-'))
                if inicio < 1 or fim > total_paginas:
                    raise ValueError(f"Intervalo {parte} inválido (1-{total_paginas}).")
                indices.update(range(inicio - 1, fim))
            else:
                p = int(parte)
                if p < 1 or p > total_paginas:
                    raise ValueError(f"Página {p} inexistente.")
                indices.add(p - 1)
        return sorted(list(indices))
    except ValueError as e:
        print(f"❌ Erro: {e}")
        sys.exit(1)

def extrair_texto(caminho_pdf, paginas=None):
    if not os.path.exists(caminho_pdf):
        print(f"❌ Erro: Arquivo '{caminho_pdf}' não encontrado.")
        return None
    try:
        reader = PdfReader(caminho_pdf)
        if reader.is_encrypted:
            print("❌ Erro: PDF protegido por senha.")
            return None
        
        total = len(reader.pages)
        indices = validar_paginas(paginas, total) if paginas else range(total)
        
        texto_final = []
        for i in indices:
            page = reader.pages[i]
            texto_final.append(page.extract_text() or "")
        return "\n".join(texto_final).strip()
    except Exception as e:
        print(f"❌ Erro crítico: {e}")
        return None

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extrator PDF Interativo")
    parser.add_argument("--input", help="Caminho do PDF")
    parser.add_argument("--pages", help="Páginas (ex: 1-3,5)")
    parser.add_argument("--output", help="Arquivo de saída")
    args = parser.parse_args()

    limpar_tela()
    print("=== 📄 BEM-VINDO AO EXTRATOR DE PDF ===\n")

    input_pdf = args.input
    if not input_pdf:
        input_pdf = input("👉 Qual o nome do arquivo PDF? ").strip()

    paginas_input = args.pages
    if not paginas_input:
        print("\n--- Configuração de Páginas ---")
        escolha = input("Deseja extrair (1) Tudo ou (2) Páginas específicas? ")
        if escolha == "2":
            paginas_input = input("   -> Digite as páginas (ex: 1-3,5): ")

    # Processamento
    print("\n⏳ Processando... Por favor, aguarde.")
    conteudo = extrair_texto(input_pdf, paginas_input)

    if conteudo:
        limpar_tela() # Limpa para focar na decisão de salvamento
        print("✅ Extração concluída com sucesso!")
        
        arquivo_saida = args.output
        if not arquivo_saida:
            print("\n--- Opções de Saída ---")
            quer_salvar = input("Deseja salvar em um arquivo .txt? (s/n): ").lower()
            if quer_salvar == 's':
                arquivo_saida = input("   -> Nome do arquivo (ex: extraido.txt): ")

        if arquivo_saida:
            with open(arquivo_saida, "w", encoding="utf-8") as f:
                f.write(conteudo)
            print(f"\n✨ Arquivo '{arquivo_saida}' criado com sucesso!")
        else:
            print("\n--- CONTEÚDO EXTRAÍDO ---\n")
            print(conteudo)