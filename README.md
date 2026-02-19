# 📄 Extrator de PDF Inteligente

Este é um projeto de linha de comando (CLI) desenvolvido em **Python** que permite a extração de texto de arquivos PDF de forma interativa ou automatizada. O projeto foi estruturado utilizando boas práticas de desenvolvimento, incluindo versionamento semântico e separação de funcionalidades por branches.



## 🎯 Objetivo
Facilitar a extração de dados de documentos PDF, permitindo que o usuário visualize o conteúdo antes de decidir se deseja salvá-lo, além de oferecer filtros por páginas específicas.

## ✨ Funcionalidades
- **Modo Interativo:** O programa guia o usuário através de perguntas (input de arquivo, seleção de páginas e opção de salvamento).
- **Interface Limpa:** Uso de comandos para limpar o terminal (`cls`/`clear`) a cada etapa, melhorando a experiência do usuário.
- **Seleção Flexível:** Extração de todas as páginas ou de intervalos específicos (ex: 1-3).
- **Tratamento de Erros:** Validação de existência de arquivos e proteção contra PDFs criptografados.

## 🛠️ Tecnologias Utilizadas
- **Linguagem:** [Python 3.x](https://www.python.org/)
- **Biblioteca:** [pypdf](https://pypdf.readthedocs.io/)
- **Versionamento:** Git & GitHub

## 🚀 Como Executar

### 1. Clonar o Repositório
```bash
git clone [https://github.com/Jottape31/pdf-extractor-joao-pedro.git](https://github.com/Jottape31/pdf-extractor-joao-pedro.git)
cd pdf-extractor-joao-pedro