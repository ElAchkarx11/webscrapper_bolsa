from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.wait import WebDriverWait

from dotenv import load_dotenv
import os

load_dotenv()

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

#Criando uma instancia do objeto Chrome WebDriver
driver = webdriver.Chrome()

#Navegando para a página que desejo
driver.get("https://siposg.furg.br/curso/996")

#Criando um clicavel na minha página
clicavel = driver.find_element(By.XPATH, "/html/body/table/tbody/tr[4]/td[3]/div/div/table[3]/tbody/tr[1]/td[2]/a")
#Clicando no elemento seleção
ActionChains(driver).click(clicavel).perform()

#Verificando o título da sanfona que se abriu
bolsa = driver.find_element(By.XPATH, "/html/body/table/tbody/tr[4]/td[3]/div/div/table[3]/tbody/tr[2]/td[2]/div/ul/li[1]/p[1]/b")
#utilizando explicit wait para esperar que o carregamento da sanfona aconteça
espera = WebDriverWait(driver, 10)
espera.until(lambda driver: bolsa.is_displayed())
#Mostrando o primeiro item da sanfona
bolsa_text = bolsa.text

#informações pessoas
remetente = "qapjuninho@gmail.com"
destinatario = "roberto.elachkar.junior@gmail.com"
senha_app = os.environ["SENHA_APP"] # sem espaços

# Configurando mensagem de email
mensagem = MIMEMultipart()
mensagem["From"] = remetente
mensagem["To"] = destinatario
mensagem["Subject"] = "Atualização da bolsa"

# Mensagem principal tranformada que aceita linguagem padrão
#Atatch - Anexa o conteúdo da minha mensagem em texto simples(plain) e UTF-8(para acentos corretos)
mensagem.attach(MIMEText(f"Estado atual da bolsa: {bolsa_text}", "plain", "utf-8"))

try:
    servidor_email = smtplib.SMTP("smtp.gmail.com", 587)
    servidor_email.starttls()
    servidor_email.login(remetente, senha_app)
    servidor_email.send_message(mensagem)
    print("E-mail enviado com sucesso!")
except Exception as e:
    print("Erro ao enviar e-mail:", e)
finally:
    servidor_email.quit()


#Saind do frame
driver.quit()
