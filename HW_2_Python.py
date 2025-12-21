import requests

ico = input("Zadajte IČO: ")

url = "https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/" + ico

response = requests.get(url)

if response.status_code == 200:
    data = response.json()  

    nazev = data["obchodniJmeno"]
    adresa = data["sidlo"]["textovaAdresa"]

    print(nazev)
    print(adresa)
else:
    print("Subjekt nebol nájdený.")
