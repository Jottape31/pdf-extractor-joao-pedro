from pypdf import PdfReader
import os

def extrair_texto_pdf(caminho_pdf):
    try:
        # Verifica se o arquivo existe
        if not os.path.exists(caminho_pdf):
            return "Erro: Arquivo não encontrado."

        reader = PdfReader(caminho_pdf)
        texto_completo = ""

        # Itera por todas as páginas
        for i, pagina in enumerate(reader.pages):
            texto_pagina = pagina.extract_text()
            if texto_pagina:
                texto_completo += f"--- Página {i+1} ---\n{texto_pagina}\n\n"
        
        return texto_completo

    except Exception as e:
        return f"Ocorreu um erro: {e}"

if __name__ == "__main__":
    arquivo = "seu_arquivo.pdf"  # Substitua pelo nome do seu PDF
    resultado = extrair_texto_pdf(arquivo)
    
    # Salvar o resultado em um arquivo .txt
    with open("resultado_extracao.txt", "w", encoding="utf-8") as f:
        f.write(resultado)
    
    print("Extração concluída! Verifique o arquivo 'resultado_extracao.txt'.")