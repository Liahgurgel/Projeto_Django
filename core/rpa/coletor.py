from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

def executar_automacao(url):
    """
    Função que abre um site e coleta o título da página
    Pode ser expandida para coletar preços, textos, etc.
    """
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Remova para ver o navegador
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=chrome_options)

    try:
        driver.get(url)
        time.sleep(3)  # Espera carregar

        # Corrigido: usar driver.title em vez de buscar <title>
        titulo = driver.title

        # Se não existir <h1>, evita quebrar o código
        try:
            primeiro_h1 = driver.find_element(By.TAG_NAME, "h1").text
        except:
            primeiro_h1 = "Não encontrado"

        return {
            "sucesso": True,
            "titulo": titulo,
            "h1": primeiro_h1,
            "url": url,
            "mensagem": "Automação concluída com sucesso!"
        }
    except Exception as e:
        return {
            "sucesso": False,
            "titulo": "",
            "h1": "",
            "url": url,
            "erro": str(e),
            "mensagem": "Erro durante a automação."
        }
    finally:
        driver.quit()
