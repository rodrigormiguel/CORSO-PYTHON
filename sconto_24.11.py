#1. chiedere all'utente un numero intero tra 0 e 100
#2. convertire tale numero da intero a float
#3. aplicare lo sconto a un prezzo fisso: variabile "listino" = 100

#glossario
# 2 variabili (1 entrata e 1 elaborata)
# 1 calcolo matematico (listino - float sconto)
# 1 out

prezzo_listino = 100

while True:
    try:
        sconto = int(input("inserisce un numero intero tra 0 e 100: "))
        if 0 <= sconto <= 100:
            break
        else:
            print("Il numero non è compreso tra 0 e 100. Riprova.")
    except ValueError:
        print("Errore: Non hai inserito un numero intero valido. Riprova.")

sconto_float = float(sconto)
print("Lo sconto applicato è: ", sconto_float)

prezzo_finale = prezzo_listino - sconto_float
print("Il prezzo finale è: ", prezzo_finale)