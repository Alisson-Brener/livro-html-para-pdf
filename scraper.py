# scraper.py

import requests
from bs4 import BeautifulSoup
from typing import List, Optional
from urllib.parse import urljoin

class BookScraper:
    """
    Uma classe para extrair (scrape) o conteúdo de um livro online.
    """
    def __init__(self, base_url: str, headers: dict, chapter_list_selector: str, chapter_link_selector: str, content_selector: str, elements_to_remove: List[str]):
        """
        Inicializa o scraper com as configurações necessárias.
        """
        self.base_url = base_url
        self.headers = headers
        self.chapter_list_selector = chapter_list_selector
        self.chapter_link_selector = chapter_link_selector
        self.content_selector = content_selector
        self.elements_to_remove = elements_to_remove
        self.session = requests.Session()
        self.session.headers.update(headers)

    def get_chapter_links(self) -> List[str]:
        """
        Busca a página principal e extrai os links para todos os capítulos.
        Retorna uma lista de URLs completas.
        """
        print(f"Buscando a lista de capítulos em: {self.base_url}")
        try:
            response = self.session.get(self.base_url)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            version_html_h4 = None
            for h4 in soup.find_all('h4'):
                if "Versão HTML" in h4.get_text():
                    version_html_h4 = h4
                    break

            if not version_html_h4:
                raise ValueError("Título 'Versão HTML' (h4) não encontrado. Verifique a estrutura do site.")

            # Pegar o próximo elemento ul depois do h4
            chapter_list_element = version_html_h4.find_next_sibling('ul')

            if not chapter_list_element:
                raise ValueError("Elemento da lista de capítulos (ul) não encontrado após 'Versão HTML'. Verifique o seletor em config.py.")

            links = []
            for item in chapter_list_element.select(self.chapter_link_selector):
                href = item.get('href')
                if href:
                    # Constrói a URL completa caso o link seja relativo
                    full_url = urljoin(self.base_url, href)
                    links.append(full_url)
            
            if not links:
                raise ValueError("Nenhum link de capítulo foi encontrado. Verifique os seletores.")

            print(f"Encontrados {len(links)} capítulos.")
            return links
        except requests.exceptions.RequestException as e:
            print(f"Erro de rede ao buscar a lista de capítulos: {e}")
            return []

    def get_chapter_content(self, url: str) -> Optional[str]:
        """
        Baixa o conteúdo de um único capítulo e o limpa.
        Retorna o HTML do conteúdo como uma string.
        """
        try:
            response = self.session.get(url)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            content_element = soup.select_one(self.content_selector)
            if not content_element:
                print(f"Aviso: Conteúdo principal não encontrado para a URL: {url}")
                return None
            
            # Remove elementos indesejados (ex: menus de navegação)
            for selector in self.elements_to_remove:
                for element in content_element.select(selector):
                    element.decompose()
            
            return str(content_element)
        except requests.exceptions.RequestException as e:
            print(f"Erro ao baixar o conteúdo do capítulo {url}: {e}")
            return None