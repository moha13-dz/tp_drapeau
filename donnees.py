import json

def charger_drapeaux(nom_fichier):
    with open(nom_fichier, 'r') as f:
        return json.load(f)