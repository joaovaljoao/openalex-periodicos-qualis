import asyncio
import os
from api import get_data
from data_processing import read_issns_from_excel, save_json, update_csv_log
from utils import rate_limiter  # Supondo que implementamos um controle de taxa em utils.py

async def fetch_and_save_data(issn, semaphore):
    async with semaphore:  # Usar um semáforo para controlar a concorrência
        try:
            # Verificar se o arquivo já existe
            if os.path.exists(f"data/{issn}.json"):
                update_csv_log(issn, "skipped", "File already exists")
                return

            result = await get_data(issn)
            if result:
                save_json(result, issn)
                update_csv_log(issn, "success", "Data fetched successfully")
            else:
                update_csv_log(issn, "error", "Request failed")
        except Exception as e:
            update_csv_log(issn, "error", str(e))  # Logar o erro específico

async def main():
    issns = read_issns_from_excel("reaMeListaFinalQualisV2.xlsx")
    semaphore = asyncio.Semaphore(10)  # Limitar a 10 requisições concorrentes

    tasks = [fetch_and_save_data(issn, semaphore) for issn in issns]
    await rate_limiter(tasks, 10)  # Usar o rate_limiter para garantir que não excedamos 10 req/s

if __name__ == '__main__':
    asyncio.run(main())
