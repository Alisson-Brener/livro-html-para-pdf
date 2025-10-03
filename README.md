# Conversor de Livro Online para PDF

Este projeto é uma ferramenta de linha de comando desenvolvida em Python para extrair o conteúdo de livros online, que estão formatados como páginas HTML, e compilá-los em um único arquivo PDF para leitura offline.

O projeto foi estruturado de forma modular e configurável, permitindo sua fácil adaptação para diferentes livros e sites.

## Funcionalidades

-   **Extração de Conteúdo Web**: Utiliza `requests` e `BeautifulSoup4` para navegar e extrair o conteúdo relevante de cada capítulo.
-   **Geração de PDF de Alta Qualidade**: Converte o HTML extraído em um PDF bem formatado usando a biblioteca `WeasyPrint`.
-   **Estrutura Modular**: O código é dividido em módulos para scraping, geração de PDF e configuração, seguindo o princípio da Separação de Responsabilidades.
-   **Configurável**: As informações específicas do site (URLs, seletores CSS) são mantidas em um arquivo `config.py`, facilitando a adaptação para outros livros.
-   **Feedback de Progresso**: Uma barra de progresso (`tqdm`) informa o status do download dos capítulos.

## Tecnologias Utilizadas

-   **Python 3.8+**
-   **Requests**: Para realizar requisições HTTP.
-   **BeautifulSoup4**: Para fazer o parsing do HTML.
-   **WeasyPrint**: Para a conversão de HTML+CSS para PDF.
-   **tqdm**: Para a criação de barras de progresso.

## Como Usar

A instalação é feita em duas etapas: primeiro, a instalação de uma dependência de sistema (GTK3) e, em seguida, a configuração do ambiente Python.

### **Passo 1: Instalar a Dependência de Sistema (GTK3)**

A biblioteca `WeasyPrint` precisa do **GTK3**, um motor de renderização, para funcionar. Ele deve ser instalado manualmente no seu sistema operacional.

#### **➡️ Para Windows**

A forma mais robusta é usar o ambiente MSYS2.

1.  **Baixe e instale o MSYS2** a partir do site oficial: [https://www.msys2.org/](https://www.msys2.org/)
    -   Durante a instalação, mantenha o diretório padrão (`C:\msys64`).
2.  Após instalar, abra o terminal do MSYS2 e execute o seguinte comando para instalar o GTK3:
    ```bash
    pacman -S mingw-w64-x86_64-gtk3
    ```
3.  **Adicione o GTK ao PATH do Windows:**
    -   Pressione a tecla Windows, procure por **"Editar as variáveis de ambiente do sistema"** e abra.
    -   Clique em "Variáveis de Ambiente...", selecione a variável `Path` na lista de "Variáveis do sistema" e clique em "Editar".
    -   Clique em "Novo" e adicione o seguinte caminho: `C:\msys64\mingw64\bin`.
    -   Clique em "OK" em todas as janelas para salvar.

#### **➡️ Para macOS**

Use o gerenciador de pacotes [Homebrew](https://brew.sh/).

```bash
brew install pango cairo libffi
```

#### **➡️ Para Linux (Debian/Ubuntu)**

Use o gerenciador de pacotes `apt`.

```bash
sudo apt-get install libpango-1.0-0 libcairo2 libffi-dev
```

### **Passo 2: Configurar o Ambiente Python**

Após instalar a dependência de sistema, configure o ambiente Python do projeto.

1.  **Clone o repositório:**
    ```bash
    git clone <URL_DO_SEU_REPOSITORIO_GIT>
    cd livro-para-pdf
    ```

2.  **Crie e ative um ambiente virtual (recomendado):**
    ```bash
    # Para Windows
    python -m venv venv
    .\venv\Scripts\activate

    # Para macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instale as dependências Python:**
    ```bash
    pip install -r requirements.txt
    ```

## Execução

Com as dependências de sistema e Python instaladas, execute o script principal:

```bash
python main.py
```

O programa irá exibir o progresso no terminal e, ao final, salvará o arquivo PDF no diretório do projeto.

## Estrutura do Projeto

```
livro-para-pdf/
├── main.py            # Ponto de entrada do programa
├── scraper.py         # Lógica de web scraping
├── pdf_generator.py   # Lógica de criação do PDF
├── config.py          # Arquivo de configuração
├── requirements.txt   # Dependências do projeto
└── README.md          # Esta documentação
```