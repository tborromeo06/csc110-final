import random
import tkinter as tk

print("SCRIPT STARTED")

root = tk.Tk()
root.title("Snake Test")
root.geometry("500x540+120+120")

box = 25
board_size = 500
score = 0
player_name = "Player"
snake = [(250, 250), (225, 250), (200, 250)]
apple = (125, 125)
dx, dy = box, 0
after_id = None
current_frame = None


def clear_screen():
    global after_id, current_frame
    if after_id is not None:
        root.after_cancel(after_id)
        after_id = None
    for key in ("<Up>", "<Down>", "<Left>", "<Right>"):
        root.unbind(key)
    if current_frame is not None:
        current_frame.destroy()
        current_frame = None


def show_start_screen():
    global current_frame
    clear_screen()
    frame = tk.Frame(root, bg="#14281d")
    frame.pack(fill="both", expand=True)

    tk.Label(frame, text="SNAKE", font=("Helvetica", 32, "bold"), fg="#74c69d", bg="#14281d").pack(pady=(90, 20))
    tk.Button(frame, text="Start Game", font=("Helvetica", 15, "bold"), bg="#40916c", fg="black", command=show_name_prompt).pack()
    current_frame = frame


def show_name_prompt():
    global current_frame
    clear_screen()
    frame = tk.Frame(root, bg="#14281d")
    frame.pack(fill="both", expand=True)

    tk.Label(frame, text="Enter Your Name", font=("Helvetica", 22, "bold"), fg="#b7e4c7", bg="#14281d").pack(pady=(90, 15))
    var = tk.StringVar()
    entry = tk.Entry(frame, textvariable=var, font=("Helvetica", 14), justify="center")
    entry.pack(pady=(0, 15))
    entry.focus_set()

    def go(_e=None):
        global player_name
        player_name = var.get().strip() or "Player"
        start_game()

    entry.bind("<Return>", go)
    tk.Button(frame, text="Play", font=("Helvetica", 14, "bold"), bg="#40916c", fg="black", command=go).pack()
    current_frame = frame


def change_dir(ndx, ndy):
    global dx, dy
    if (ndx, ndy) != (-dx, -dy):
        dx, dy = ndx, ndy


def spawn_apple():
    free = [
        (c * box, r * box)
        for c in range(board_size // box)
        for r in range(board_size // box)
        if (c * box, r * box) not in snake
    ]
    return random.choice(free) if free else (0, 0)


def start_game():
    global score, snake, apple, dx, dy, current_frame, canvas, score_label
    clear_screen()
    score = 0
    snake = [(250, 250)]
    dx, dy = box, 0
    apple = spawn_apple()

    frame = tk.Frame(root, bg="#1b4332")
    frame.pack(fill="both", expand=True)

    hud = tk.Frame(frame, bg="#081c15", height=40, padx=10, pady=6)
    hud.pack(fill="x")
    hud.pack_propagate(False)

    tk.Label(hud, text=f"Player: {player_name}", font=("Helvetica", 12, "bold"), fg="#d8f3dc", bg="#081c15").pack(side="left")
    score_label = tk.Label(hud, text=f"Score: {score}", font=("Helvetica", 12, "bold"), fg="black", bg="#081c15")
    score_label.pack(side="right")

    canvas = tk.Canvas(frame, width=board_size, height=board_size, highlightthickness=0, bg="#255942")
    canvas.pack()

    root.bind("<Up>", lambda _e: change_dir(0, -box))
    root.bind("<Down>", lambda _e: change_dir(0, box))
    root.bind("<Left>", lambda _e: change_dir(-box, 0))
    root.bind("<Right>", lambda _e: change_dir(box, 0))

    current_frame = frame
    game_loop()


def draw_board():
    canvas.delete("all")
    for r in range(board_size // box):
        for c in range(board_size // box):
            x1, y1 = c * box, r * box
            color = "#2d6a4f" if (r + c) % 2 == 0 else "#255942"
            canvas.create_rectangle(x1, y1, x1 + box, y1 + box, fill=color, outline="#1e4d38")

    ax, ay = apple
    canvas.create_oval(ax + 3, ay + 3, ax + box - 3, ay + box - 3, fill="#e63946", outline="#9b2226", width=2)
    canvas.create_rectangle(ax + box // 2 - 1, ay + 1, ax + box // 2 + 2, ay + 6, fill="#38b000", outline="")

    for i, (sx, sy) in enumerate(snake):
        fill = "#27ae60" if i == 0 else "#2ecc71"
        canvas.create_oval(sx + 2, sy + 2, sx + box - 2, sy + box - 2, fill=fill, outline="#145a32", width=2)


def game_loop():
    global snake, apple, score, after_id
    head = (snake[0][0] + dx, snake[0][1] + dy)
    if head[0] < 0 or head[0] >= board_size or head[1] < 0 or head[1] >= board_size or head in snake[:-1]:
        show_end_screen()
        return

    snake.insert(0, head)
    if head == apple:
        score += 1
        score_label.config(text=f"Score: {score}")
        apple = spawn_apple()
    else:
        snake.pop()

    draw_board()
    after_id = root.after(140, game_loop)


def show_end_screen():
    global current_frame
    clear_screen()
    frame = tk.Frame(root, bg="#2b0d12")
    frame.pack(fill="both", expand=True)

    tk.Label(frame, text="End game", font=("Helvetica", 30, "bold"), fg="#ff758f", bg="#2b0d12").pack(pady=(90, 12))
    tk.Label(frame, text=f"{player_name} — Score: {score}", font=("Helvetica", 14), fg="#ffe5ec", bg="#2b0d12").pack(pady=(0, 24))
    tk.Button(frame, text="Try again", font=("Helvetica", 15, "bold"), bg="#e63946", fg="black", command=start_game).pack()
    current_frame = frame


show_start_screen()
root.update()
root.lift()
root.mainloop()
print("MAINLOOP ENDED")