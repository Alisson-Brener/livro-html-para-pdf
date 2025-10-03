# main.py

import os
from tqdm import tqdm  # Biblioteca para criar barras de progresso

# Importa as configurações e classes dos outros módulos
import config
from scraper import BookScraper
from pdf_generator import generate_pdf

def main():
    """
    Função principal que orquestra o processo de scraping e geração de PDF.
    """
    print("--- INICIANDO CONVERSOR DE LIVRO ONLINE PARA PDF ---")

    # 1. Inicializa o scraper com as configurações do arquivo config.py
    scraper = BookScraper(
        base_url=config.BASE_URL,
        headers=config.HEADERS,
        chapter_list_selector=config.CHAPTER_LIST_SELECTOR,
        chapter_link_selector=config.CHAPTER_LINK_SELECTOR,
        content_selector=config.CONTENT_SELECTOR,
        elements_to_remove=config.ELEMENTS_TO_REMOVE
    )

    # 2. Obtém a lista de URLs dos capítulos
    chapter_links = scraper.get_chapter_links()

    if not chapter_links:
        print("Nenhum capítulo encontrado. Encerrando o programa.")
        return

    # 3. Itera sobre os links e baixa o conteúdo de cada capítulo
    all_chapters_content = []
    # tqdm cria uma barra de progresso visualmente agradável
    for link in tqdm(chapter_links, desc="Baixando Capítulos"):
        content = scraper.get_chapter_content(link)
        if content:
            all_chapters_content.append(content)

    if not all_chapters_content:
        print("Não foi possível baixar o conteúdo de nenhum capítulo. Encerrando.")
        return

    # 4. Gera o PDF a partir do conteúdo combinado
    generate_pdf(
        chapter_contents=all_chapters_content,
        output_filename=config.OUTPUT_FILENAME,
        base_url=config.BASE_URL,
        title="Engenharia de Software Moderna"
    )

    print("\n--- PROCESSO FINALIZADO ---")
    print(f"O livro foi salvo em: {os.path.abspath(config.OUTPUT_FILENAME)}")

if __name__ == "__main__":
    main()