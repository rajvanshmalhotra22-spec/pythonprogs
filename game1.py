import tkinter as tk
import random

# ---------- Game Setup ----------
WIDTH = 400
HEIGHT = 500

root = tk.Tk()
root.title("Simple Shooter")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

# ---------- Player ----------
player = canvas.create_rectangle(180, 450, 220, 480, fill="lime")
player_speed = 20

# ---------- Lists ----------
bullets = []
enemies = []

score = 0
score_text = canvas.create_text(
    10, 10, anchor="nw", fill="white",
    font=("Arial", 14),
    text="Score: 0"
)

# ---------- Functions ----------
def move_left(event):
    canvas.move(player, -player_speed, 0)

def move_right(event):
    canvas.move(player, player_speed, 0)

def shoot(event):
    x1, y1, x2, y2 = canvas.coords(player)
    bullet = canvas.create_rectangle(
        (x1 + x2) / 2 - 3, y1 - 10,
        (x1 + x2) / 2 + 3, y1,
        fill="yellow"
    )
    bullets.append(bullet)

def spawn_enemy():
    x = random.randint(20, WIDTH - 20)
    enemy = canvas.create_rectangle(
        x - 15, 0, x + 15, 30,
        fill="red"
    )
    enemies.append(enemy)
    root.after(1000, spawn_enemy)

def update():
    global score

    # Move bullets
    for bullet in bullets[:]:
        canvas.move(bullet, 0, -10)
        if canvas.coords(bullet)[3] < 0:
            canvas.delete(bullet)
            bullets.remove(bullet)

    # Move enemies
    for enemy in enemies[:]:
        canvas.move(enemy, 0, 5)
        if canvas.coords(enemy)[1] > HEIGHT:
            canvas.delete(enemy)
            enemies.remove(enemy)

    # Collision detection
    for bullet in bullets[:]:
        bx1, by1, bx2, by2 = canvas.coords(bullet)
        for enemy in enemies[:]:
            ex1, ey1, ex2, ey2 = canvas.coords(enemy)
            if bx1 < ex2 and bx2 > ex1 and by1 < ey2 and by2 > ey1:
                canvas.delete(bullet)
                canvas.delete(enemy)
                bullets.remove(bullet)
                enemies.remove(enemy)
                score += 1
                canvas.itemconfig(score_text, text=f"Score: {score}")
                break

    root.after(30, update)

# ---------- Controls ----------
root.bind("<Left>", move_left)
root.bind("<Right>", move_right)
root.bind("<space>", shoot)

# ---------- Start Game ----------
spawn_enemy()
update()

root.mainloop()
