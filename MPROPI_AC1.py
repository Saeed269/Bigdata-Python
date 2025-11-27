# Tasca 1. Escriure un programa que demani a l’usuari el seu nom i mostri per consola el missatge 
# ‘Hola món...’ seguit del nom de l’usuari.
nom = input ("Si us plau, introdueix el teu nom ")
print ("Hola món " + nom)

# Tasca 2. Escriure un programa que demani a l’usuari dos nombres enters i retorni per consola la 
# seva divisió.
a = float(input("Introdueix el primer nombre enter: "))
b = float(input("Introdueix el segon nombre enter: "))
resultado = a/b 
print (resultado)

# Tasca 3. Un ciutadà major de 16 anys i amb uns ingressos anuals superiors a 22000 euros està 
# obligat a fer la declaració de la renta. Escriu un programa que demani aquestes dades a l’usuari 
# i li digui si ha de fer o no la declaració. Fes ús de la sentència if
edat = int(input("Quina edat tens?"))
ingressos = float(input("Quins son els teus ingressos anuals"))
if edat > 16 and ingressos > 22000:
   print ("Has de fer la declaració de la renda.")
else: 
   print ("No has de fer la declaració de la renda.")

# Tasca 4. Fes un programa que demani la nota numèrica a l’usuari i retorni la seva qualificació
# Classificació de notes
nota = float(input("Introdueix la nota (0-10): "))

if 0 <= nota < 4.5:
    print("Insuficient")
elif 4.5 <= nota < 5.5:
    print("Suficient")
elif 5.5 <= nota < 7:
    print("Bé")
elif 7 <= nota < 9:
    print("Notable")
elif 9 <= nota <= 10:
    print("Excel·lent")
else:
    print("Nota fora de rang!")

# Tasca 5. Escriure un programa que demani l’edat a l’usuari i printi per pantalla tots els anys 
# transcorreguts des del seu naixement. Fes servir la sentència for


# Tasca 6. Escriu un programa que repeteixi per consola tot el que l’usuari introdueixi (per input), 
# fins que l’usuari escrigui la paraula ‘sortir’. Fes servir la sentència while.
paraula="sortir"
while(paraula != "sortir"):
    paraula = (input("introdueix dades"))
    print(paraula)

# Tasca 7. Escriu un programa que demani a l’usuari el nombre de files i pinti per consola un 
# triangle d’asteriscs
files = int(input("Quantes files?: "))

for i in range(1, files + 1):
    print("*" * i)
