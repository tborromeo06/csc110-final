import tkinter as tk
import random

# Setup window and canvas
root = tk.Tk()
root.title("Simple Snake")
canvas = tk.Canvas(root, width=400, height=400, bg="black")
canvas.pack()

box = 20
snake = [(200, 200)]
apple = (100, 100)
dx, dy = box, 0

# Listen for arrow keys
def change_dir(new_dx, new_dy):
    global dx, dy
    if (new_dx, new_dy) != (-dx, -dy):  # Prevent reversing directly into itself
        dx, dy = new_dx, new_dy

root.bind("<Up>", lambda e: change_dir(0, -box))
root.bind("<Down>", lambda e: change_dir(0, box))
root.bind("<Left>", lambda e: change_dir(-box, 0))
root.bind("<Right>", lambda e: change_dir(box, 0))

def game_loop():
    global snake, apple, dx, dy

    # Move snake head
    head = (snake[0][0] + dx, snake[0][1] + dy)

    # Check wall or self collision (Game Over -> Reset)
    if head[0] < 0 or head[0] >= 400 or head[1] < 0 or head[1] >= 400 or head in snake:
        snake = [(200, 200)]
        dx, dy = box, 0
    else:
        snake.insert(0, head)

        # Check if apple is eaten
        if head == apple:
            apple = (random.randint(0, 19) * box, random.randint(0, 19) * box)
        else:
            snake.pop()

    # Draw everything
    canvas.delete("all")
    canvas.create_rectangle(apple[0], apple[1], apple[0] + box, apple[1] + box, fill="red")
    for x, y in snake:
        canvas.create_rectangle(x, y, x + box, y + box, fill="lime")

    root.after(150, game_loop)  # Run game at 10 FPS

game_loop()
root.mainloop()