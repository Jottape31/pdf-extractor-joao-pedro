import argparse
import os
import sys
from pypdf import PdfReader
import re

def validar_paginas(string_paginas, total_paginas):
    """
    Trata a string de páginas (ex: '1-3,5') e converte para índices Python.
    """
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
        print(f"❌ Erro de validação: {e}")
        sys.exit(1)

def extrair_texto(caminho_pdf, paginas=None):
    """
    Extrai texto usando a biblioteca pypdf com tratamento de erros.
    """
    if not os.path.exists(caminho_pdf):
        print(f"❌ Erro: O arquivo '{caminho_pdf}' não foi encontrado.")
        return None

    try:
        reader = PdfReader(caminho_pdf)
        
        # Requisito 3: PDF Criptografado
        if reader.is_encrypted:
            try:
                # Tenta abrir se a senha for vazia, senão falha
                reader.decrypt("")
            except:
                print("❌ Erro: PDF criptografado ou protegido por senha.")
                return None

        total = len(reader.pages)
        indices = validar_paginas(paginas, total) if paginas else range(total)
        
        texto_acumulado = []
        for i in indices:
            page = reader.pages[i]
            conteudo_pag = page.extract_text()
            if conteudo_pag:
                texto_acumulado.append(f"--- Página {i+1} ---\n{conteudo_pag}")

        resultado = "\n\n".join(texto_acumulado).strip()
        
        # Requisito 3: PDF sem texto extraível
        if not resultado:
            print("⚠️ Aviso: Nenhum texto extraído. O PDF pode ser uma imagem.")
            return None

        return resultado

    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        return None

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extrator de PDF Inteligente")
    parser.add_argument("--input", help="Caminho do PDF")
    parser.add_argument("--pages", help="Páginas (ex: 1-3,5)")
    parser.add_argument("--output", help="Arquivo .txt de saída")

    args = parser.parse_args()

    # --- MODO INTERATIVO (Perguntas) ---
    input_pdf = args.input
    if not input_pdf:
        input_pdf = input("📄 Qual o nome/caminho do arquivo PDF? ").strip()

    # Pergunta sobre as páginas
    paginas_input = args.pages
    if not paginas_input:
        escolha_pag = input("📖 Deseja extrair (1) Todas as páginas ou (2) Páginas específicas? ")
        if escolha_pag == "2":
            paginas_input = input("   -> Digite as páginas (ex: 1-3,5): ").strip()
        else:
            paginas_input = None  # Extrai tudo

    # Executa a extração
    conteudo = extrair_texto(input_pdf, paginas_input)

    if conteudo:
        # Pergunta sobre salvar
        arquivo_saida = args.output
        if not arquivo_saida:
            quer_salvar = input("💾 Deseja salvar o resultado em um arquivo .txt? (s/n): ").lower()
            if quer_salvar == 's':
                arquivo_saida = input("   -> Digite o nome do arquivo de saída (ex: resultado.txt): ").strip()

        # Resultado Final
        if arquivo_saida:
            with open(arquivo_saida, "w", encoding="utf-8") as f:
                f.write(conteudo)
            print(f"✅ Sucesso! Texto salvo em: {arquivo_saida}")
        else:
            print("\n--- CONTEÚDO DO PDF ---")
            print(conteudo)