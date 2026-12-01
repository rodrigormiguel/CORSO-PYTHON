import math
import random
import operator

#studiare cosa è la LISTA
#sutidiare cosa è il DIZIONARIO
# dizionario_operatori = {"+" : operator.add,"-" : operator.sub,"*" : operator.mul,"/" : operator.truediv}

# 4 ** 2 = è uguale a 4 elevato a 2
# // = è uguale a divisore intero

def calcolatrice():
    # 1. Definisci la lista con gli operatori consentiti
    operatori = ['+', '-', '*', '/']
    
    # 2. Chiedi il primo numero
    x = float(input("Inserisci il primo numero: "))
    
    # 3. Chiedi l'operatore e controlla che sia nella lista
    operatore = input(f"Scegli l'operatore {operatori}: ")
    
    if operatore not in operatori:
        print("Errore: questo operatore non è nella lista!")
        return  # Ferma la funzione se l'operatore non è valido
        
    # 4. Chiedi il secondo numero
    y = float(input("Inserisci il secondo numero: "))
    
    # 5. Esegui il calcolo
    if operatore == '+':
        risultato = x + y
    elif operatore == '-':
        risultato = x - y
    elif operatore == '*':
        risultato = x * y
    elif operatore == '/':
        if y == 0:
            print("Errore: non puoi dividere per zero!")
            return
        risultato = x / y

    print(f"Risultato: {x} {operatore} {y} = {risultato}")

# Avvia la calcolatrice
calcolatrice()


#per pulire il terminale scrivere diretamente nel terminale la parola "clear"