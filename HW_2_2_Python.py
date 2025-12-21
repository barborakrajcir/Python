import requests
nazev = input("Zadejte názov subjektu: ")

headers = {
    "accept": "application/json",
    "Content-Type": "application/json"
}

data = '{"obchodniJmeno": "' + nazev + '"}'

response = requests.post(
    "https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/vyhledat",
    headers=headers,
    data=data
)

vysledek = response.json()
pocet_subjektu = vysledek.get("pocetCelkem")
print("Nalezeno subjektov:", pocet_subjektu)

subjekty = vysledek.get("ekonomickeSubjekty", [])

for subjekt in subjekty:
    jmeno = subjekt.get("obchodniJmeno")
    ico = subjekt.get("ico")
    print(jmeno + ", " + ico)
