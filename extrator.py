import argparse
import os
import sys
from pypdf import PdfReader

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
    parser = argparse.ArgumentParser(description="Extrator de PDF com pypdf")
    parser.add_argument("--input", required=True, help="Caminho do PDF")
    parser.add_argument("--pages", help="Páginas (ex: 1-3,5)")
    parser.add_argument("--output", help="Arquivo .txt de saída")

    args = parser.parse_args()
    resultado = extrair_texto(args.input, args.pages)

    if resultado:
        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(resultado)
            print(f"✅ Salvo em: {args.output}")
        else:
            print(resultado)