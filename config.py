# config.py

# URL principal do livro que será baixado
BASE_URL = "https://engsoftmoderna.info/"

# Nome do arquivo PDF que será gerado
OUTPUT_FILENAME = "Engenharia_de_Software_Moderna.pdf"

# Cabeçalhos HTTP para simular um navegador e evitar bloqueios
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

# Seletores CSS para encontrar os elementos na página
# Isso torna o scraper mais adaptável a mudanças no layout do site
CHAPTER_LIST_SELECTOR = 'h4:contains("Versão HTML") + ul'  # O elemento que contém a lista de capítulos
CHAPTER_LINK_SELECTOR = 'a'   # O seletor para os links dentro da lista
CONTENT_SELECTOR = 'div.col-md-offset-1.col-lg-offset-3'     # O elemento que contém o conteúdo principal de um capítulo

# Lista de elementos a serem removidos do conteúdo de cada capítulo
ELEMENTS_TO_REMOVE = ['nav']