import requests 
from bs4 import BeautifulSoup

link = "https://fieam.org.br/sesi/trabalhe-conosco"

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36"}

requisicao = requests.get(link, headers=headers)

# print(requisicao)
# print(requisicao.text)

site = BeautifulSoup(requisicao.text, "html.parser")

# pesquisa = site.find_all("main")
# print(pesquisa)

peqsuisa2 = site.find_all("h2", class_="premium-blog-entry-title")
print(peqsuisa2)