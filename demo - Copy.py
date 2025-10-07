import time
import tkinter as tk
from PIL import Image, ImageTk

import random
import string

def stylize(text):
    lower = 'abcdefghijklmnopqrstuvwxyz'
    lower_stylized = '𝓪𝓫𝓬𝓭𝓮𝓯𝓰𝓱𝓲𝓳𝓴𝓵𝓶𝓷𝓸𝓹𝓺𝓻𝓼𝓽𝓾𝓿𝔀𝔁𝔂𝔃'
    upper = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    upper_stylized = '𝓐𝓑𝓒𝓓𝓔𝓕𝓖𝓗𝓘𝓙𝓚𝓛𝓜𝓝𝓞𝓟𝓠𝓡𝓢𝓣𝓤𝓥𝓦𝓧𝓨𝓩'
    table = str.maketrans(lower + upper, lower_stylized + upper_stylized)
    return text.translate(table)

# Matrix effect function
def show_matrix_effect():
    # Create top, bottom, left, and right canvases for matrix effect
    box_width = 450
    window_width = 1920
    extra_width = 45
    box_x = 450 - extra_width
    box_y = 0
    top_height = 442
    bottom_height = 512
    left_canvas = tk.Canvas(root, width=box_width, height=1080, bg='black', highlightthickness=0)
    left_canvas.place(x=0, y=0)
    right_canvas = tk.Canvas(root, width=box_width, height=1080, bg='black', highlightthickness=0)
    right_canvas.place(x=window_width - box_width, y=0)
    persistent_box_top = tk.Canvas(root, width=window_width - 2 * box_width + 2 * extra_width, height=top_height, bg='black', highlightthickness=0)
    persistent_box_top.place(x=box_x, y=box_y)
    persistent_box_bottom = tk.Canvas(root, width=window_width - 2 * box_width + 2 * extra_width, height=bottom_height, bg='black', highlightthickness=0)
    box_y_bottom = 1080 - bottom_height
    persistent_box_bottom.place(x=box_x, y=box_y_bottom)

    columns_top_bottom = 20
    columns_side = 10
    rows_top = 50
    rows_bottom = 50
    rows_side = 50
    font_size = 23
    chars = string.ascii_letters + string.digits + 'あいうえおアイウエオカキクケコサシスセソ'
    drops_top = [0 for _ in range(columns_top_bottom)]
    drops_bottom = [0 for _ in range(columns_top_bottom)]
    drops_left = [0 for _ in range(columns_side)]
    drops_right = [0 for _ in range(columns_side)]

    def draw_top():
        persistent_box_top.delete('all')
        for row in range(rows_top):
            for i in range(columns_top_bottom):
                x = i * (persistent_box_top.winfo_width() // columns_top_bottom)
                y = row * font_size + drops_top[i] * font_size
                char = random.choice(chars)
                persistent_box_top.create_text(x, y, text=char, fill='#39FF14', font=('Consolas', font_size, 'bold'))
        for i in range(columns_top_bottom):
            if drops_top[i] * font_size < persistent_box_top.winfo_height() - rows_top * font_size:
                drops_top[i] += 1
            else:
                drops_top[i] = 0
        root.after(50, draw_top)

    def draw_bottom():
        persistent_box_bottom.delete('all')
        for row in range(rows_bottom):
            for i in range(columns_top_bottom):
                x = i * (persistent_box_bottom.winfo_width() // columns_top_bottom)
                y = row * font_size + drops_bottom[i] * font_size
                char = random.choice(chars)
                persistent_box_bottom.create_text(x, y, text=char, fill='#39FF14', font=('Consolas', font_size, 'bold'))
        for i in range(columns_top_bottom):
            if drops_bottom[i] * font_size < persistent_box_bottom.winfo_height() - rows_bottom * font_size:
                drops_bottom[i] += 1
            else:
                drops_bottom[i] = 0
        root.after(50, draw_bottom)

    def draw_left():
        left_canvas.delete('all')
        for row in range(rows_side):
            for i in range(columns_side):
                x = i * (box_width // columns_side)
                y = row * font_size + drops_left[i] * font_size
                char = random.choice(chars)
                left_canvas.create_text(x, y, text=char, fill='#39FF14', font=('Consolas', font_size, 'bold'))
        for i in range(columns_side):
            if drops_left[i] * font_size < left_canvas.winfo_height() - rows_side * font_size:
                drops_left[i] += 1
            else:
                drops_left[i] = 0
        root.after(50, draw_left)

    def draw_right():
        right_canvas.delete('all')
        for row in range(rows_side):
            for i in range(columns_side):
                x = i * (box_width // columns_side)
                y = row * font_size + drops_right[i] * font_size
                char = random.choice(chars)
                right_canvas.create_text(x, y, text=char, fill='#39FF14', font=('Consolas', font_size, 'bold'))
        for i in range(columns_side):
            if drops_right[i] * font_size < right_canvas.winfo_height() - rows_side * font_size:
                drops_right[i] += 1
            else:
                drops_right[i] = 0
        root.after(50, draw_right)

    draw_top()
    draw_bottom()
    draw_left()
    draw_right()
    # Remove effect after 5 seconds
    def cleanup():
        persistent_box_top.destroy()
        persistent_box_bottom.destroy()
        left_canvas.destroy()
        right_canvas.destroy()
    root.after(5000, cleanup)

secret_number = None
attempts = 0
mode = 'set_secret'  # 'set_secret' or 'guess'



def on_submit():
    global secret_number, attempts, mode
    value = entry.get()
    if not value.isdigit():
        feedback.config(text=stylize("Please enter a valid number."))
        return
    if mode == 'set_secret':
        secret_number = int(value)
        entry.delete(0, tk.END)
        submit_btn.config(text=stylize("Guess"))
        instructions.config(text=stylize("Enter your guess:"))
        feedback.config(text=stylize("Secret number set! Now start guessing."))
        mode = 'guess'
        attempts = 0
    else:
        attempts += 1
        guess_num = int(value)
        if guess_num < secret_number:
            feedback.config(text=stylize("Too low! Try again."))
        elif guess_num > secret_number:
            feedback.config(text=stylize("Too high! Try again."))
        else:
            feedback.config(text=stylize(f"Correct! The number was {secret_number}. You guessed it in {attempts} tries.\nTime to play again!"))
            show_matrix_effect()
            root.after(5000, reset_game)
            root.after(5000, reset_game)


def reset_game():
    global secret_number, attempts, mode
    secret_number = None
    attempts = 0
    mode = 'set_secret'
    entry.config(state='normal')
    entry.delete(0, tk.END)
    submit_btn.config(state='normal', text=stylize("Set Secret"))
    instructions.config(text=stylize("Enter the secret number:"))
    feedback.config(text="")

root = tk.Tk()
root.title("Number Guessing Game")
root.attributes('-alpha', 1)

# Load and set background image
try:
    bg_image = Image.open("sky.png").resize((1920, 1080), Image.Resampling.LANCZOS)
    root.geometry("1920x1080")
    bg_photo = ImageTk.PhotoImage(bg_image)
    bg_label = tk.Label(root, image=bg_photo, borderwidth=0)
    bg_label.image = bg_photo  # Keep reference to avoid garbage collection
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
    bg_label.lower()  # Ensure background stays at the back
except Exception as e:
    print(f"Background image not found or could not be loaded: {e}")

frame = tk.Frame(root, bg=None)
frame.place(relx=0.5, rely=0.5, anchor='center')

entry_font = ('Arial', 32)
instructions = tk.Label(frame, text=stylize("Enter the secret number:"))
instructions.pack(pady=10)
entry = tk.Entry(frame, width=46, font=entry_font, fg='#25a8fb', justify='center')
entry.pack(pady=5)
submit_btn = tk.Button(frame, text=stylize("Set Secret"), command=on_submit)
submit_btn.pack(pady=5)

feedback = tk.Label(frame, text="")
feedback.pack(pady=10)

root.mainloop()
