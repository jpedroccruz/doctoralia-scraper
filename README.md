# Projeto LICS - Scraper de Medicamentos

Um aplicativo em Python que realiza web scraping da plataforma Doctoralia para coletar perguntas e respostas sobre medicamentos, gerando datasets em CSV para análise.

## 📋 Funcionalidades

- **Extração de Dados**: Coleta perguntas e respostas sobre medicamentos do site Doctoralia.
- **Paginação Automática**: Navega por todas as páginas disponíveis de um medicamento.
- **Parsing HTML**: Utiliza BeautifulSoup4 para extrair informações estruturadas.
- **Geração de Datasets**: Cria dois arquivos CSV:
  - `{medicamento}-questions.csv`: Contém perguntas (id; pergunta)
  - `{medicamento}-answers.csv`: Contém respostas (id; questionId; resposta)
- **Tipagem Estática**: Código com type hints para melhor manutenção.

## 🛠 Dependências

- **requests**: Para fazer requisições HTTP
- **beautifulsoup4**: Para parsing e extração de HTML
- **urllib3, certifi, charset-normalizer, idna, soupsieve**: Dependências transitivas

Versões exatas estão em [requirements.txt](requirements.txt).

## 📦 Instalação

### Pré-requisitos

- Python 3.11 ou superior
- Git

### Passos para instalar

1. **Clone o repositório**:

```bash
git clone https://github.com/jpedroccruz/doctoralia-scraper.git
cd doctoralia-scraper
```

2. **Crie um ambiente virtual**:

```powershell
py -m venv .venv
```

3. **Ative o ambiente virtual** (Windows PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Se receber erro de permissão:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

4. **Instale as dependências**:

```powershell
pip install -r requirements.txt
```

## 🚀 Como usar

Execute o script principal:

```powershell
python main.py
```

Quando solicitado, insira o nome do medicamento:

```
Insira o nome do medicamento: dorflex
```

O programa irá:

1. Buscar todas as páginas de perguntas do medicamento
2. Extrair cada pergunta e suas respostas
3. Gerar dois arquivos CSV no diretório atual

**Exemplo de saída**:

```
Obtendo dados da página /medicamentos/dorflex/perguntas/1
Obtendo dados da página /medicamentos/dorflex/perguntas/2
CSV gerados: dorflex-questions.csv e dorflex-answers.csv
```

## 📁 Estrutura dos CSVs

### dorflex-questions.csv

```
id;questions
0;Posso tomar Dorflex com cerveja?
1;Qual é a dose recomendada?
```

### dorflex-answers.csv

```
id;questionId;answer
0;0;Não é recomendável misturar Dorflex com bebidas alcoólicas...
1;0;O álcool pode aumentar efeitos colaterais...
2;1;A dose recomendada é de uma cápsula a cada 4 horas...
```

## 📝 Estrutura do Código

- `getData(medication: str)`: Realiza o scraping da plataforma Doctoralia
- `createDataset(data: list[Question], medication: str)`: Gera os arquivos CSV
- `main()`: Função principal que orquestra o fluxo

## 🔒 .gitignore

Os seguintes arquivos são ignorados no Git:

- `*.csv`: Arquivos de dados gerados
- `.venv/`: Ambiente virtual (recriado localmente)

## ⚠️ Notas Importantes

- Medicamentos sem perguntas retornam erro informativo.
- URLs inválidas são tratadas com mensagens de erro claras.
- Caracteres especiais (`;`) em textos são substituídos por vírgulas para evitar conflitos com delimitador CSV.

## 📄 Licença

Este projeto é fornecido como está para fins educacionais.

---

Desenvolvido por jpedroccruz em Python 3.12
