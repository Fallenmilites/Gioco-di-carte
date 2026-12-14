#gioco di carte, si parte con 2 carta e bisogna arrivare a 10, le str valgolo 0.5
#banco si ferma quando ha un valore == 6.0
import random
mazzo =  [1.0,2.0,3.0,4.0,5.0,6.0,7.0,"regina","cavaliere","re"] * 4
figure = ["regina","cavaliere","re"]
banco = []
mano = []

def pescaPartenza():
    m1= random.choice(mazzo)
    m2= random.choice(mazzo)
    b1= random.choice(mazzo)
    global b2
    b2= random.choice(mazzo)
    # ^^ carta nascosta ^^
    global banco
    global mano
    banco = banco + [b1] + [b2]
    mano = mano + [m1] + [m2]

    print("La tua mano è: ", m1 ," , ", m2 , ". Vale: ", valore(mano))
    print("Il banco ha: ", b1, ". E una carta (?).")
    
    
def pesca(player):
#@param player: list - banco / mano
    carta = random.choice(mazzo)
    player = player.append(carta)
    print("E' stato pescato: ", carta, " .")
    return player

def valore(player):
#@param player: list - banco / mano
    count= 0
    for val in player:
        for figura in figure:
            if val == figura :
                val = 0.5
        count = count + val
    return count

def giocoMano():
    while True:
        if valore(mano) > 10.0 :
            return
        else:
            play = input("Vuoi pescare? (y/n)....")
            if play == "n" :
                return
        
            elif play == "y":
                pesca(mano)
                print("La tua mano vale: ", valore(mano), " .")
                if valore(mano) == 10.0 :
                    print("Complimenti! Hai fatto 10.")
                    return
                elif valore(mano) > 10.0 :
                    print("Perdincibacco, hai sballato!")
                    return

def giocoBanco():
    if valore(banco) == 10.0 :
        print("La carta ? del banco era: ", b2, ". Il banco ha fatto 10.")
        return
    elif valore(banco) == 6.0 or valore(banco) > 6.0 and valore(banco) <= 10.0 :
        print("Il banco ha raggiunto la soglia massima, la carta ? era: ", b2, ". Il banco non gioca.")
    else:
        while valore(banco) < 6.0 :
            pesca(banco)
            valore(banco)
            print("Il banco vale: ", valore(banco), " .")
        print("Il banco ha raggiunto la soglia massima.")

def restart():
    want = input("Vuoi giocare di nuovo? (y/n)....")
    if want == "n" :
        return
    elif want == "y":
        global mano
        global banco
        mano = []
        banco = []
        gioco()

def gioco():
    pescaPartenza()
    giocoMano()
    giocoBanco()

    if valore(mano) > 10.0 :
        if valore(banco) > 10.0 :
            print("Entrambi i player hanno sballato, nessuno vince.")
        else:
            print("Hai perso.")
    elif valore(mano) <= 10.0 and valore(mano) > valore(banco) :
        print("Complimenti hai vinto.")
    elif valore(mano) <= 10.0 and valore(mano) < valore(banco) and valore(banco) <= 10.0 :
        print("Hai perso.")
    #^^ condizioni di vincita ^^

    restart()

    
gioco()