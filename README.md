# Periódicos da lista Qualis no OpenAlex

Código do estudo apresentado no EBBC (2024) sobre os periódicos da lista Qualis/CAPES: coleta dos metadados
dos periódicos no **OpenAlex** a partir do ISSN e cruzamento com os **dados abertos da CAPES** sobre produção
e docentes da pós-graduação.

## O que tem aqui

- `src/api.py`: consulta assíncrona à API do OpenAlex (`/sources/issn:{ISSN}`) com `aiohttp`.
- `src/main.py`: lê a lista de ISSNs, dispara as requisições com semáforo (até 10 simultâneas) e limite de
  taxa, salva cada resposta em JSON e registra o resultado de cada ISSN num log CSV.
- `src/data_processing.py` e `src/utils.py`: leitura da lista, gravação de JSON, log e controle de taxa.
- `notebooks/open_alex.ipynb`: versão exploratória da coleta por ISSN e da busca de trabalhos (`/works`) por
  periódico.
- `notebooks/tranforma_dados_abertos_capes.ipynb`: trata os arquivos de produção bibliográfica da CAPES
  (Sucupira), extrai o ISSN com expressões regulares e cruza com os programas de pós-graduação.
- `notebooks/docentes.ipynb` e `notebooks/quantitativos.ipynb`: contagem de docentes por área de avaliação
  e quantitativos de periódicos por área.

## Como usar

```bash
pip install -r requirements.txt
cd src && python main.py      # espera a lista de periódicos com a coluna ISSN
```

Os arquivos de dados abertos da CAPES devem ser baixados do Portal de Dados Abertos e colocados em `dados/`.
Versão pública em commit único, sem dados coletados nem saídas dos notebooks.
