# definisci una variabile ("etichetta") che indichi se il traffico sta scorrendo o no.
# crea uno schema condizionale che rispecchi lo stato del semaforo.
# Per ogni stato del semaforo indica se il traffico attraversa il semaforo, rallenta o si ferma.

# Step 1
# dichiaro una variabile che riguarda e si riconoscono le macchine

traffico = "fermo" # il trafico parte da fermo 
#stati_semaforo[verde, giallo, rosso]

# Step 2
# definisco il semaforo come variabile

semaforo = "rosso" # valore di partenza del semaforo

# Step 3
# flowchart OPPURE discorso logico SE semaforo = rosso le macchine sono ferme



# Step 4
# Codice

import time


while True:
    time.sleep(5)
    if semaforo == "verde":                 # verifica se il semaforo è verde
        traffico = "scorre"                 # se il semaforo è verde il traffico scorre
        semaforo = "giallo"                 # cambia lo stato del semaforo in quello sucessivo
        print("Il traffico scorre")
        time.sleep(5)
    
    if semaforo == "giallo":
        traffico = "rallenta"
        semaforo = "rosso"                  # cambia lo stato del semaforo in quello sucessivo
        print("Il traffico rallenta")
        time.sleep(5)
    
    if semaforo == "rosso":
        traffico = "si ferma"
        semaforo = "verde"
        print("Il traffico è fermo")        # cambia lo stato del semaforo in quello sucessivo
        time.sleep(5)
    
   # elif semaforo not in stati_semaforo:
    #    print("il semaforo è rotto e il traffico va a cazzo")

# Step 5
# testing + messa in produzione

