# pdf_generator.py

from weasyprint import HTML, CSS
from typing import List

# Estilos CSS para formatar o PDF de forma limpa
PDF_STYLES = """
@page {
    size: A4;
    margin: 2.5cm;
}
body { 
    font-family: 'Times New Roman', serif;
    line-height: 1.6;
    font-size: 12pt;
}
h1, h2, h3, h4, h5, h6 { 
    font-family: 'Arial', sans-serif;
    page-break-after: avoid; 
    font-weight: bold;
}
h1 {
    page-break-before: always; /* Cada H1 (título de capítulo) começa em uma nova página */
    font-size: 24pt;
}
h2 {
    font-size: 18pt;
}
pre, code {
    background-color: #f4f4f4;
    border: 1px solid #ddd;
    padding: 10px;
    page-break-inside: avoid;
    white-space: pre-wrap; /* Quebra de linha em blocos de código */
    word-wrap: break-word;
}
img { 
    max-width: 100%; 
    height: auto;
    display: block;
    margin: 1em 0;
}
"""

def generate_pdf(chapter_contents: List[str], output_filename: str, base_url: str, title: str):
    """
    Combina o conteúdo de vários capítulos e gera um único arquivo PDF.
    
    :param chapter_contents: Uma lista de strings, onde cada string é o HTML de um capítulo.
    :param output_filename: O nome do arquivo PDF a ser salvo.
    :param base_url: A URL base para resolver links relativos de imagens/CSS.
    :param title: O título do livro para a página de rosto.
    """
    print("Combinando o conteúdo dos capítulos...")
    
    # Adiciona uma página de rosto simples
    full_html = f"""
    <html>
    <head>
        <meta charset="UTF-8">
        <title>{title}</title>
    </head>
    <body>
        <div style="text-align: center; page-break-after: always;">
            <h1>{title}</h1>
        </div>
    """
    
    full_html += "".join(chapter_contents)
    full_html += "</body></html>"
    
    print(f"Gerando o arquivo PDF: {output_filename}")
    try:
        html = HTML(string=full_html, base_url=base_url)
        css = CSS(string=PDF_STYLES)
        html.write_pdf(output_filename, stylesheets=[css])
        print("PDF gerado com sucesso!")
    except Exception as e:
        print(f"Ocorreu um erro ao gerar o PDF com WeasyPrint: {e}")