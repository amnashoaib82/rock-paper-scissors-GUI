import tkinter as tk
import random

def play(choice):
    options = ["Rock", "Paper", "Scissors"]
    computer = random.choice(options)

    if choice == computer:
        result = "It's a Tie! 😐"
        color = "blue"
    elif (choice == "Rock" and computer == "Scissors") or \
         (choice == "Paper" and computer == "Rock") or \
         (choice == "Scissors" and computer == "Paper"):
        result = "You Win! 🎉"
        color = "green"
    else:
        result = "You Lost! The computer outsmarted you 🤖💥"
        color = "red"

    result_label.config(text=f"Computer chose: {computer}\n{result}", fg=color)

root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("350x250")
root.config(bg="#f0f0f0")

title_label = tk.Label(root, text="Rock Paper Scissors Game", font=("Arial", 14, "bold"), bg="#f0f0f0")
title_label.grid(row=0, column=0, columnspan=3, pady=10)

tk.Label(root, text="Choose your move:", font=("Arial", 12), bg="#f0f0f0").grid(row=1, column=0, columnspan=3, pady=5)

rock_btn = tk.Button(root, text="🪨 Rock", width=10, font=("Arial", 11), bg="#d3d3d3", command=lambda: play("Rock"))
rock_btn.grid(row=2, column=0, padx=5, pady=5)

paper_btn = tk.Button(root, text="📄 Paper", width=10, font=("Arial", 11), bg="#d3d3d3", command=lambda: play("Paper"))
paper_btn.grid(row=2, column=1, padx=5, pady=5)

scissors_btn = tk.Button(root, text="✂️ Scissors", width=10, font=("Arial", 11), bg="#d3d3d3", command=lambda: play("Scissors"))
scissors_btn.grid(row=2, column=2, padx=5, pady=5)

result_label = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#f0f0f0")
result_label.grid(row=3, column=0, columnspan=3, pady=20)

root.mainloop()
