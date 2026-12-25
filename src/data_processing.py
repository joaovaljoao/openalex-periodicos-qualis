import pandas as pd
import json
import os
import csv

def read_issns_from_excel(file_path):
    df = pd.read_excel(file_path)
    return df["ISSN"].tolist()

def save_json(data, issn):
    if not os.path.exists('data'):
        os.makedirs('data')
    with open(f"data/{issn}.json", "w") as f:
        json.dump(data, f)

def update_csv_log(issn, status, description):
    # Definir o caminho para o arquivo CSV
    log_file_path = 'request_log.csv'
    
    # Definir os nomes das colunas
    fieldnames = ['ISSN', 'Status', 'Description']
    
    # Checar se o arquivo já existe
    file_exists = os.path.isfile(log_file_path)
    
    # Abrir o arquivo no modo de adição, criar se não existir
    with open(log_file_path, 'a', newline='') as csvfile:
        # Criar um objeto writer
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        # Se o arquivo não existir, escrever o cabeçalho
        if not file_exists:
            writer.writeheader()
        
        # Escrever a linha de log
        writer.writerow({'ISSN': issn, 'Status': status, 'Description': description})

