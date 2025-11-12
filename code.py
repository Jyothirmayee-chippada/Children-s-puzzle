import tkinter as tk
from tkinter import *
from tkinter.font import Font
import pygame

pygame.init()
pygame.mixer.init()
pygame.mixer.music.load("Digital-Transformation(1).mp3")
pygame.mixer.music.play(-1)
def display_frame(frame, grid_frame):
    for i in range(5):
        for j in range(5):
            grid_frame[i][j]["text"] = frame[i][j]

def move_square(frame, row, col, empty_row, empty_col):
    frame[row][col], frame[empty_row][empty_col] = frame[empty_row][empty_col], frame[row][col]


def solve_puzzle(initial_frame, moves):
    frame = initial_frame.copy()
    empty_row, empty_col = find_empty_position(frame)

    display_frame(frame, grid_frame)

    for move in moves:
        if move == 'U' and empty_row > 0:
            move_square(frame, empty_row - 1, empty_col, empty_row, empty_col)
            empty_row -= 1
            #display_frame(frame, grid_frame)
        elif move == 'D' and empty_row < 4:
            move_square(frame, empty_row + 1, empty_col, empty_row, empty_col)
            empty_row += 1
            #display_frame(frame, grid_frame)
        elif move == 'L' and empty_col > 0:
            move_square(frame, empty_row, empty_col - 1, empty_row, empty_col)
            empty_col -= 1
            #display_frame(frame, grid_frame)
        elif move == 'R' and empty_col < 4:
            move_square(frame, empty_row, empty_col + 1, empty_row, empty_col)
            empty_col += 1
            #display_frame(frame, grid_frame)

        display_frame(frame, grid_frame)

def find_empty_position(frame):
    for i in range(5):
        for j in range(5):
            if frame[i][j] == ' ':
                return i, j
    return -1, -1

def on_solve_button_click():
    initial_frame = []
    for i in range(5):
        s1 = entry_frames[i].get()
        if len(s1) == 5:
            initial_frame.append(list(s1))
        else:
            tk.messagebox.showerror("Error", "Invalid input format")
            return

    moves = entry_moves.get()
    solve_puzzle(initial_frame, moves)

# GUI setup
def start_game():

    root = tk.Tk()
    root.title("Children's Puzzle Solver")
    root.configure(bg="light green")
    root.geometry("1600x900")
    #initial_frame_pos = [[i,j],for i in range(len(initial_frame)) ,for j in range(len(initial_frame))]
    #print(initial_frame_pos)
    global grid_frame
    grid_frame = [[None for _ in range(5)] for _ in range(5)]
    for i in range(5):
        for j in range(5):
            cell_label = tk.Label(root, text="", width=14, height=7, borderwidth=2, relief="solid", bg="pink",font=("arial",8))
            cell_label.grid(row=i, column=j, padx=5, pady=5)
            grid_frame[i][j] = cell_label
    global entry_frames
    entry_frames = []
    for i in range(5):
        label = Label(root, text="Enter 5 alphabets in each row with one empty space in a row", font=("italian",15), bg="violet")
        label.grid(row=10,column=8)
        label.place(x=550,y=5)
        entry_frame = tk.Entry(root,width=20,font=('Arial', 32), bg="light blue")
        entry_frame.grid(row=i, column=10, padx=50, pady=0)
        entry_frames.append(entry_frame)
    move_buttons = ['U', 'D', 'L', 'R']
    for move in move_buttons:
        button = tk.Button(root, text=move, font=("Arial", 20), command=lambda m=move: move_button_click(m))
        button.grid(row=7, column=move_buttons.index(move), padx=10, pady=10)


    btn_solve = tk.Button(root, text="START PUZZLE",font=("ARIAL",20), command=on_solve_button_click, bg="green")
    btn_solve.grid(row=6, column=0, columnspan=6, padx=4, pady=5)
    root.mainloop()
    root = tk.Tk()
    root.title("Background Image Example")
    
    # Load the background image
    
    # Add other widgets on top of the background image
    label = tk.Label(root, text="Hello, Background Image!", font=("Helvetica", 18))
    label.pack(pady=20)
    
    button = tk.Button(root, text="Click Me")
    button.pack()
    
    root.mainloop()

#if __name__ == "__main__":
 #   main()
root1=tk.Tk()
root1.geometry("1600x900")
root1.title("start")
bg_image = PhotoImage(file="puzzle.png")
   # bg_image.geometry("100x100")
    
    # Create a label widget to display the background image
bg_label = tk.Label(root1, image=bg_image)
bg_label.place(relwidth=1, relheight=1)
    
btn = tk.Button(root1, text="Start Game",font=("Times New Roman",40), command=lambda:[root1.withdraw(),start_game()], bg="black",fg="yellow")
btn.pack(padx=150,pady=150)
btn.pack(side='bottom')
root1.mainloop()