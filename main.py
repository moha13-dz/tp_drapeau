import donnees
import dessin


drapeaux = donnees.charger_drapeaux("flags.json")


print("1. France")
print("2. Allemagne")
print("3. Italie")
print("4. Algérie")  


choix = int(input("Choix : ")) - 1


dessin.generer_drapeau(drapeaux[choix])