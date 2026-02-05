# Visualizando o codigo HTML de uma pagina com o urllib.request
from html.parser import HTMLParser
from urllib.request import urlopen


def getSource(url):
    response = urlopen(url)
    html = response.read()
    return html.decode()


html = getSource('https://www.youtube.com/@gnomituz')
print(html)


# Filtrando todos os links que existe na url indicada com o html.parser
class MyParser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            for attr in attrs:
                if attr[0] == 'href':
                    print(attr[1])


parcer = MyParser()
parcer.feed(html)
