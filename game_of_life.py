from tkinter import *

lunghezza = 800
altezza = 500
dim_casella = 15
righe = altezza // dim_casella
colonne = lunghezza // dim_casella



root = Tk()
root.title("Game of Life")

canvas = Canvas(root, width=lunghezza, height=altezza, bg="grey")
canvas.pack()

mappa = [[0 for x in range(colonne)] for x in range(righe)] # mappa = matrice di righe e colonne in cui i quadratini sono tutte uguali a 0

avvio = False


def start():
    global avvio
    avvio = not avvio
    if avvio:
        agg()

def agg():
    global mappa
    nuova_mappa = [[0 for x in range(colonne)] for x in range(righe)] # i quadrati vengono messo tutti a 0
    for r in range(righe):
        for c in range(colonne):
            vicini_vivi = vicini(r,c)
            if mappa[r][c] == 1 and vicini_vivi in [2, 3]:
                nuova_mappa[r][c] = 1
            elif mappa[r][c] == 0 and vicini_vivi == 3:
                nuova_mappa[r][c] = 1
    mappa = nuova_mappa                                                # dopo aver visto i vicini vengono messi a 1 quelli rimasti vivi o nati
    agg_mappa()
    if avvio:
        root.after(100, agg)    #continua l'aggiornamento con un ritardo di 100 se avvio è ancora vero

def vivo(click):
    r  = click.y // dim_casella
    c = click.x // dim_casella      #trova coordinate del puto cliccato
    mappa[r][c] = 1 - mappa[r][c]       #se era già acceso viene spento
    agg_mappa() 

def agg_mappa():
    canvas.delete('all')        #viene cancellata tutta la mappa
    for r in range(righe):          
        for c in range(colonne):        
            if mappa[r][c] == 1:        #viene ciclata tutta la mappa e ogni cella viva viene colorata come un quadrato giallo
                x = c * dim_casella
                y = r * dim_casella
                x1 = x + dim_casella
                y1 = y + dim_casella            #calcolo degli estremi del quadratino giallo
                canvas.create_rectangle(x,y,x1,y1,fill='yellow')        #disegno del quadratino giallo

def vicini(r,c):
    vivi  = 0
    for i in [-1,0,1]:
        for j in [-1,0,1]:              #cicla tutte le celle adiacenti
            if i == 0 and j == 0:       #saltiamo la cella stessa
                continue

            vicino_r = r + i
            vicino_c = c + j      #calcoliamo le coordinate della cella
            
            if 0 <= vicino_r < righe and 0 <= vicino_c < colonne:   #controlliamo se è all'interno della mappa
                vivi += mappa[vicino_r][vicino_c]                   #aggiunigamo la cella trovata a vivi 
    return vivi  

canvas.bind("<Button-1>", vivo)  #"<Button-1>" tasto sinistro del muose

start_button = Button(root, text="Start/Stop", width=15, height=2, font=(8), command=start, activebackground='black',activeforeground='white')
start_button.pack()

root.mainloop()
