import requests
from bs4 import BeautifulSoup
import re
import itertools

def extrair_texto_da_url(url):
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')

        # Remove scripts e estilos
        for script in soup(['script', 'style']):
            script.decompose()

        return soup.get_text()
    except Exception as e:
        print(f"[!] Erro ao acessar a URL: {e}")
        return ""

def limpar_texto(texto):
    palavras = re.findall(r'\b[A-Za-z0-9]{4,20}\b', texto.lower())
    palavras_unicas = list(set(palavras))
    return palavras_unicas

def gerar_variacoes(palavras):
    comuns = ['123', '2024', '2025', 'empresa', '@', 'br', '!']
    variacoes = set()

    for palavra in palavras:
        for sufixo in comuns:
            variacoes.add(palavra + sufixo)
            variacoes.add(sufixo + palavra)
            variacoes.add(palavra.capitalize() + sufixo)

    # combinações de 2 palavras
    for combo in itertools.combinations(palavras, 2):
        variacoes.add(combo[0] + combo[1])
        variacoes.add(combo[0].capitalize() + combo[1])
        variacoes.add(combo[0] + combo[1].capitalize())

    return sorted(variacoes)

def salvar_em_arquivo(lista, nome_arquivo):
    with open(nome_arquivo, 'w') as f:
        for item in lista:
            f.write(f"{item}\n")
    print(f"[✓] Wordlist salva como: {nome_arquivo}")

def main():
    url = input("Digite a URL do site da empresa (ex: https://empresa.com): ").strip()
    texto = extrair_texto_da_url(url)
    
    if not texto:
        print("[!] Nenhum conteúdo foi extraído.")
        return

    palavras = limpar_texto(texto)
    print(f"[+] {len(palavras)} palavras-chave extraídas.")

    variacoes = gerar_variacoes(palavras)
    print(f"[+] {len(variacoes)} possíveis senhas geradas.")

    salvar_em_arquivo(variacoes, "wordlist_empresa.txt")

if __name__ == "__main__":
    main()
