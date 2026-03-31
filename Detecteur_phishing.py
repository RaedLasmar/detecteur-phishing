import re 
def analyse_url():
    score=0 
    url = input("Entrez le lien que vous voulez verifier:")
    if re.search(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}",url):
        print("L'url contient une adresse IP !!!")
        score+=1
    else :
        print("Pas d'adresse IP detecté")

    mots_suspect = ["login","verify", "secure", "bank", "paypal", "account", "update"]

    if any(mot in url for mot in mots_suspect):
        print("Il ya un mot suspect dans L'url")
        score+=1
    else:
        print("Pas de mot suspect dans L'url")

    if url.startswith("http://"):
        print("Le protocole n'est pas secure")
        score+=1
    else :
        print("Le protocole est bon")
    if "@" in url:
        print("L'url contient un @ suspect")
        score+=1
    else:
        print("Pas de @ détecté")
    if len(url)>75:
        print("L'url est beaucoup trop long")
        score+=1
    else:
        print("La taille de L'url est normal")
    print("----Resultat de l'analyse----")
    if score >= 3 :
        print(f"L'url est dangereuse !!, {score}/5")
    elif score==1 or score==2:
        print(f"L'url est suspecte, méfiez vous ! {score}/5")
    else:
        print(f"L'url est saine,{score}/5")
def main():
    analyse_url()
main()
