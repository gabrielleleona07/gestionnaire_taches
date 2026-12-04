"""Gestionnaire de taches - PArtie 1 (Git hub / Git) .""" 
## Ce programme permet de gerer des taches dans la console

taches = []
prochain_id = 1

def saisir_text(message,  obligatoire=True): 
    while True:
        texte = input(message).strip()
        if texte or not obligatoire:
            return texte
        print("Erreur : ce champ ne peut pas etre pas vide.")

def saisir_entier(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Erreur : veuillez entrer un nombre entier.")

def trouver_tache(id_tache):
    for tache in taches:
        if tache["id"] == id_tache:
            return tache
    return None

def formater_tache(tache):
    etat = "[x]" if tache["terminee"] else "[ ]"
    return f"{etat} #{tache['id']} - {tache['titre']} : {tache['description']}"

def ajouter_tache():
    global prochain_id
    titre = saisir_text("Titre de la tache : ")
    description = saisir_text("Description (facultatif) : ", obligatoire=False)
    taches.append({
        "id": prochain_id,
        "titre": titre,
        "description": description,
        "terminee": False
    })
    print(f"Tache #{prochain_id} ajoutee. ")
    prochain_id += 1

def afficher_taches():
    if not taches:
        print("Aucune tache pour le moment. ")
        return
    for tache in taches:
        print(formater_tache(tache))

def rechercher_tache():
    mot = saisir_text("Mot a rechercher : ").lower()
    resultats = [t for t in taches
                 if mot in t["titre"].lower() or mot in t["description"].lower()]
    if not resultats:
        print("Aucune tache trouvée.")
        return
    for tache in resultats:
        print(formater_tache(tache))

def modifier_tache():
    id_tache = saisir_entier("Numero de la tache a modifier : ")
    tache = trouver_tache(id_tache)
    if tache is None:
        print("Erreur : aucune tache avec ce numero.")
        return
    print("Laisser vide pour conserver la valeur actuelle.")
    nouveau_titre = saisir_text(f"Titre ({tache['titre']}): ", obligatoire=False)
    nouvelle_desc = saisir_text(f"Description ({tache['description']}): ",
                                obligatoire=False)
    if nouveau_titre:
        tache["titre"] = nouveau_titre
    if nouvelle_desc:
        tache["description"] = nouvelle_desc
    print("Tache modifiee.")

def supprimer_tache():
    id_tache = saisir_entier("Numero de la tache a supprimer : ")
    tache = trouver_tache(id_tache)
    if tache is None:
        print("Erreur : aucune tache avec ce numero.")
        return
    confirmation = saisir_text(f"Supprimer '{tache['titre']}' (o/n) ? ").lower()
    if confirmation == "o":
        taches.remove(tache)
        print("Tache supprimee.")
    else:
        print("Suppression annulee.")

def terminer_tache():
    id_tache = saisir_entier("Numero de la tache terminee : ")
    tache = trouver_tache(id_tache)
    if tache is None:
        print("Erreur : aucune tache avec ce numero.")
        return
    if tache["terminee"]:
        print("Cette tache est deja terminee.")
        return
    tache["terminee"] = True
    print("Tache marquee comme terminee.")   

def afficher_menu():
    print("\n--- Gestionnaire de taches ---")
    print("1. Ajouter une tache")
    print("2. Afficher toutes les taches")
    print("3. Rechercher une tache")
    print("4. Modifier une tache")
    print("5. Supprimer une tache")
    print("6. Marquer une tache comme terminee") 
    print("0. Quitter")

def main():
    actions = {
        1: ajouter_tache,
        2: afficher_taches,
        3: rechercher_tache,
        4: modifier_tache,
        5: supprimer_tache,
        6: terminer_tache


    }
    while True:
        afficher_menu()
        choix = saisir_entier("Votre choix : ")
        if choix == 0:
            print("Au revoir !")
            break
        action = actions.get(choix)
        if action is None:
            print("Erreur : choix invalide.")
        else:
            action()

if __name__ == "__main__":
    main()