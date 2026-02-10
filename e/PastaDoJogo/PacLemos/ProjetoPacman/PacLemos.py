import tkinter as tk
import random
from PIL import Image, ImageTk

mapa = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 2, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 1],
    [1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1],
    [1, 3, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 3, 1, 0, 0, 3, 1],
    [1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1],
    [1, 3, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 3, 1],
    [1, 0, 0, 0, 1, 3, 0, 0, 3, 1, 0, 0, 3, 1, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]

pontos = 0
vidas = 3
pastilhas_objetos = {}

def desenhar_mapa():
    for linha_idx, linha in enumerate(mapa):
        for col_idx, celula in enumerate(linha):
            x1 = col_idx * 40
            y1 = linha_idx * 40
            x2 = x1 + 40
            y2 = y1 + 40

            if celula == 1:
                canvas.create_rectangle(x1, y1, x2, y2, fill="#003366", outline="black")
            elif celula == 2: #Pac-Lemos:D
                x_centro = x1 + 20
                y_centro = y1 + 20
                if sprite_pacman:
                    canvas.create_image(x_centro, y_centro, image=sprite_pacman, tags="pacman")
                else:
                    canvas.create_oval(x1+5, y1+5, x2-5, y2-5, fill="yellow", tags="pacman")
            elif celula == 3:
                id_comida = canvas.create_oval(x1+15, y1+15, x2-15, y2-15, fill="white")
                pastilhas_objetos[(linha_idx, col_idx)] = id_comida
            elif celula == 4:
                x_centro = x1 + 20
                y_centro = y1 + 20
                if sprite_fantasma:
                    canvas.create_image(x_centro, y_centro, image=sprite_fantasma, tags="fantasma")
                else:
                    canvas.create_rectangle(x1+5, y1+5, x2-5, y2-5, fill="red", tags="fantasma")

root = tk.Tk()

try:
    img_pac = Image.open("pacman.png")

    img_pac = img_pac.resize((35, 35), Image.NEAREST)
    sprite_pacman = ImageTk.PhotoImage(img_pac)
except:
    print("Erro: Certifique-se De que 'pacman.png' está na mesma pasta!")
    sprite_pacman = None

try:
    img_fan_pil = Image.open("fantasma.png")
    img_fan_pil = img_fan_pil.resize((35, 35), Image.NEAREST)
    sprite_fantasma = ImageTk.PhotoImage(img_fan_pil)
except:
    print("Erro: Verifique se 'fantasma.png' está na pasta!")
    sprite_fantasma = None


label_pontos = tk.Label(root, text="PONTOS: 0 | VIDAS : 3", font=("Arial", 14, "bold"), fg="white", bg="black")
label_pontos.pack()
root.title("PacLemos Engine V1")

canvas = tk.Canvas(root, width=800, height=520, bg="black")
canvas.pack()

desenhar_mapa()

pos_pacman = {"linha": 1, "coluna": 1}

def mover(event):

    global pontos
    nova_linha = pos_pacman["linha"]
    nova_coluna = pos_pacman["coluna"]

    if event.keysym == "Up":    nova_linha -= 1
    if event.keysym == "Down":  nova_linha += 1
    if event.keysym == "Left":  nova_coluna -= 1
    if event.keysym == "Right": nova_coluna += 1

    if mapa[nova_linha][nova_coluna] != 1:
        dx = (nova_coluna - pos_pacman["coluna"]) * 40
        dy = (nova_linha - pos_pacman["linha"]) * 40
        canvas.move("pacman", dx, dy)

        pos_pacman["linha"] = nova_linha
        pos_pacman["coluna"] = nova_coluna

        if mapa[nova_linha][nova_coluna] == 3:
            mapa[nova_linha][nova_coluna] = 0
            id_comida = pastilhas_objetos[(nova_linha, nova_coluna)]
            canvas.delete(id_comida)
            pontos+= 10
            label_pontos.config(text=f"PONTOS: {pontos}")
        if mapa[nova_linha][nova_coluna] == 4:
            label_pontos.config(text="PERDEU FIM DE JOGO NOOB L ! KKK", fg="red")
            root.unbind("<Up>")
            root.unbind("<Down>")
            root.unbind("<Left>")
            root.unbind("<Right>")
            print("O Fantasma te pegou KKKKKKKKK")

    else:
        print("Bateu na parede!")

root.bind("<Up>", mover)
root.bind("<Down>", mover)
root.bind("<Left>", mover)
root.bind("<Right>", mover)

pos_fantasma = {"linha": 1, "coluna": 18}

def mover_fantasma_ia(): #Atualizado 10/02/2026 Implementado real ia
    global pos_fantasma, vidas
    global pontos

    dist_linha = pos_pacman["linha"] - pos_fantasma["linha"]
    dist_coluna = pos_pacman["coluna"] - pos_fantasma["coluna"]

    direcoes = []

    if abs(dist_linha) > abs(dist_coluna):

        direcoes.append((1 if dist_linha > 0 else -1, 0))
        direcoes.append((0, 1 if dist_coluna > 0 else -1))
    else:
        direcoes.append((0, 1 if dist_coluna > 0 else -1))
        direcoes.append((1 if dist_linha > 0 else -1, 0))

    opcoes_restantes = [(-1, 0), (1,0), (0, -1), (0, 1)]
    for opc in opcoes_restantes:
        if opc not in direcoes:
            direcoes.append(opc)

    for dl, dc in direcoes:
        nova_l = pos_fantasma["linha"] + dl
        nova_c = pos_fantasma["coluna"] + dc

        if mapa[nova_l][nova_c] != 1:
            dx = (nova_c - pos_fantasma["coluna"]) * 40
            dy = (nova_l - pos_fantasma["linha"]) * 40

            canvas.move("fantasma", dx, dy)
            pos_fantasma["linha"] = nova_l
            pos_fantasma["coluna"] = nova_c


            if pos_fantasma["linha"] == pos_pacman ["linha"] and \
                pos_fantasma["coluna"] == pos_pacman["coluna"]:

                vidas -= 1
                label_pontos.config(text=f"PONTOS: {pontos} | VIDAS: {vidas}")

                if vidas > 0:

                    dx_pac = (1 - pos_pacman["coluna"]) * 40
                    dy_pac = (1 - pos_pacman["linha"]) * 40
                    canvas.move("pacman", dx_pac, dy_pac)
                    pos_pacman["linha"], pos_pacman["coluna"] = 1, 1

                    dx_fan = (18 - pos_fantasma["coluna"]) * 40
                    dy_fan = (1 - pos_fantasma["linha"]) * 40
                    canvas.move("fantasma", dx_fan, dy_fan)
                    pos_fantasma["linha"], pos_fantasma["coluna"] = 1, 18

                    print(f"Você morreu Noobzão! Vidas restantes: {vidas}")
                else:
                    label_pontos.config(text="GAME OVER! KKKKK NOOBZÃO! L!!", fg="red")
                    root.unbind("<Up>")
                    root.unbind("<Down>")
                    root.unbind("<Left>")
                    root.unbind("<Right>")
                    return

            break

    root.after(400, mover_fantasma_ia)



root.bind("<Up>", mover); root.bind("<Down>", mover)

mapa[1][18] = 0
mover_fantasma_ia()
root.mainloop()