# Obre el CSV
with open("./assets/test.csv", "r") as f:
    # Llegir totes les línies
    fitxer = f.read()
    fitxer_net = fitxer.strip()                # treure espais en blanc del principi i final del fitxer
    linies = fitxer_net.split("\n")                # separar les línies del fitxer 
    header, *rows = linies              # desempaquetar la primera linia a header i la resta a rows

# Parsejar el CSV
alumnes = []
for row in rows:
    camps = row.split(",")                                # separar els camps en una llista (split)
    nom, cognoms, nota, assignatures = camps         # desempaquetar cada camp en una variable distinta
    nota = float(nota)                           # convertir la nota a decimal
    # Split de les assignatures i neteja espais
    assignatures_list = [a.strip() for a in assignatures.split("|")]
    # Crear diccionari per alumne
    alumne = {
        "nom_complet": f"{nom} {cognoms}",  # concatenació
        "nota": nota,
        "assignatures": assignatures_list
    }
    alumnes.append(alumne)

# Iteració
# Per cada alumne, mostrar: Nom complet + nota + assignatures separades per |
for alumne in alumnes:
    nom_complet = alumne["nom_complet"]
    nota = alumne["nota"]
    assignatures = " | ".join(alumne["assignatures"])  
    print(f"{nom_complet}: {nota} - {assignatures}")

