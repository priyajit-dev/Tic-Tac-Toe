# I used simple comments with the help of AI to explain the important
# parts of this project, so anyone reading the code can understand it easily.
from tkinter import *

root = Tk()
root.geometry("485x650")
root.resizable(False, False)
root.title("Tic Tac Toe")


frame1 = Frame(root)
frame1.pack(padx=20, pady=20)

titleLabel = Label(
    frame1,
    text="Tic Tac Toe",
    height=1,
    width=10,
    fg="blue",
    bg="black",
    font=("Arial ", 30, "bold"),
)

titleLabel.grid(row=0, column=0)


frame2 = Frame(root)
frame2.pack()


# The board stores the value of each position
board = {
    1: " ",
    2: " ",
    3: " ",
    4: " ",
    5: " ",
    6: " ",
    7: " ",
    8: " ",
    9: " ",
}


turn = "x"
winningLabel = None
Drawlabel = None
game_over = False


def checkForWin(player):

    # Check all rows
    if board[1] == board[2] and board[2] == board[3] and board[3] == player:
        return True

    elif board[4] == board[5] and board[5] == board[6] and board[6] == player:
        return True

    elif board[7] == board[8] and board[8] == board[9] and board[9] == player:
        return True

    # Check all columns
    elif board[1] == board[4] and board[4] == board[7] and board[7] == player:
        return True

    elif board[2] == board[5] and board[5] == board[8] and board[8] == player:
        return True

    elif board[3] == board[6] and board[6] == board[9] and board[9] == player:
        return True

    # Check both diagonals
    elif board[1] == board[5] and board[5] == board[9] and board[9] == player:
        return True

    elif board[3] == board[5] and board[5] == board[7] and board[7] == player:
        return True

    return False


def checkfordraw():

    # If there is still an empty position, the game is not a draw
    for i in board.keys():
        if board[i] == " ":
            return False

    return True


def minimax(board, ismaxmizing):

    # Check the result of the current board
    if checkForWin("o"):
        return 1

    if checkForWin("x"):
        return -1

    if checkfordraw():
        return 0

    if ismaxmizing:
        bestscore = -100

        # Try every possible move for the computer
        for key in board.keys():
            if board[key] == " ":
                board[key] = "o"

                score = minimax(board, False)

                # Undo the move after checking it
                board[key] = " "

                if score > bestscore:
                    bestscore = score

        return bestscore

    else:
        bestscore = 100

        # Try every possible move for the player
        for key in board.keys():
            if board[key] == " ":
                board[key] = "x"

                score = minimax(board, True)

                # Undo the move after checking it
                board[key] = " "

                if score < bestscore:
                    bestscore = score

        return bestscore


def computer_Play():

    bestscore = -100
    bestmove = 0

    # Check every empty position and find the best move
    for key in board.keys():
        if board[key] == " ":

            board[key] = "o"

            score = minimax(board, False)

            # Undo the temporary move
            board[key] = " "

            if score > bestscore:
                bestscore = score
                bestmove = key

    board[bestmove] = "o"


def update_board():

    # Update the GUI buttons according to the board dictionary
    for key in board.keys():
        buttons_list[key - 1]["text"] = board[key]


def play(event):
    global turn, winningLabel, Drawlabel
    global game_over

    # Don't allow any more moves after the game ends
    if game_over == True:
        return

    button = event.widget
    buttontext = str(button)
    clicked = buttontext[-1]

    # Get the button number from its Tkinter widget name
    if clicked == "n":
        clicked = 1
    else:
        clicked = int(clicked)

    # Only allow empty buttons to be clicked
    if button["text"] == " ":

        if turn == "x":

            button["text"] = "X"
            board[clicked] = turn

            # Check if the player won
            if checkForWin(turn) == True:

                winningLabel = Label(
                    frame1,
                    text=f"{turn} wins the game",
                    bg="orange",
                    font=("Arial", 18, "bold"),
                )

                winningLabel.grid(row=1, column=0, columnspan=3, pady=(10, 10))

                game_over = True

                # Disable all board buttons
                for button in buttons_list:
                    button["state"] = "disabled"

                return

            # Check if the player's move filled the board
            if checkfordraw() == True:

                Drawlabel = Label(
                    frame1,
                    text="The game is draw",
                    bg="orange",
                    font=("Arial", 18, "bold"),
                )

                Drawlabel.grid(row=2, column=0, columnspan=3, pady=(10, 10))

                game_over = True

                for button in buttons_list:
                    button["state"] = "disabled"

                return

            # Let the computer make its move
            turn = "o"
            computer_Play()
            update_board()

            # Check if the computer won
            if checkForWin("o") == True:

                winningLabel = Label(
                    frame1,
                    text="O wins the game",
                    bg="orange",
                    font=("Arial", 18, "bold"),
                )

                winningLabel.grid(row=2, column=0, columnspan=3, pady=(10, 10))

                game_over = True

                for button in buttons_list:
                    button["state"] = "disabled"

                return

            # Check if the computer's move resulted in a draw
            if checkfordraw() == True:

                Drawlabel = Label(
                    frame1,
                    text="The game is draw",
                    bg="orange",
                    font=("Arial", 18, "bold"),
                )

                Drawlabel.grid(row=2, column=0, columnspan=3, pady=(10, 10))

                game_over = True

                for button in buttons_list:
                    button["state"] = "disabled"

                return

            # Give the turn back to the player
            turn = "x"

        else:

            # O player's move
            button["text"] = "O"
            board[clicked] = turn

            # Check if O won
            if checkForWin(turn) == True:

                winningLabel = Label(
                    frame1,
                    text=f"{turn} wins the game",
                    bg="orange",
                    font=("Arial", 18, "bold"),
                )

                winningLabel.grid(row=2, column=0, columnspan=3, pady=(10, 10))

                game_over = True

                for button in buttons_list:
                    button["state"] = "disabled"

                return

            # Give the turn back to X
            turn = "x"

            # Check if the game is a draw
            if checkfordraw() == True:

                Drawlabel = Label(
                    frame1,
                    text="The game is draw",
                    bg="orange",
                    font=("Arial", 18, "bold"),
                )

                Drawlabel.grid(row=2, column=0, columnspan=3, pady=(10, 10))

                game_over = True

                for button in buttons_list:
                    button["state"] = "disabled"

                return


def restart():

    global turn, game_over

    # Reset all buttons
    for button in buttons_list:
        button["text"] = " "
        button["state"] = "normal"

    # Clear the board dictionary
    for i in board.keys():
        board[i] = " "

    turn = "x"
    game_over = False

    # Remove the winner message
    if winningLabel is not None:
        winningLabel.grid_remove()

    # Remove the draw message
    if Drawlabel is not None:
        Drawlabel.grid_remove()


# First row

button1 = Button(
    frame2,
    text=" ",
    height=2,
    width=4,
    font=("arial", 30),
    bg="yellow",
    fg="black",
    relief=RAISED,
    borderwidth=3,
)

button1.grid(row=0, column=0)
button1.bind("<Button-1>", play)


button2 = Button(
    frame2,
    text=" ",
    height=2,
    width=4,
    font=("arial", 30),
    bg="yellow",
    fg="black",
    relief=RAISED,
    borderwidth=3,
)

button2.grid(row=0, column=1)
button2.bind("<Button-1>", play)


button3 = Button(
    frame2,
    text=" ",
    height=2,
    width=4,
    font=("arial", 30),
    bg="yellow",
    fg="black",
    relief=RAISED,
    borderwidth=3,
)

button3.grid(row=0, column=2)
button3.bind("<Button-1>", play)


# Second row

button4 = Button(
    frame2,
    text=" ",
    height=2,
    width=4,
    font=("arial", 30),
    bg="yellow",
    fg="black",
    relief=RAISED,
    borderwidth=3,
)

button4.grid(row=1, column=0)
button4.bind("<Button-1>", play)


button5 = Button(
    frame2,
    text=" ",
    height=2,
    width=4,
    font=("arial", 30),
    bg="yellow",
    fg="black",
    relief=RAISED,
    borderwidth=3,
)

button5.grid(row=1, column=1)
button5.bind("<Button-1>", play)


button6 = Button(
    frame2,
    text=" ",
    height=2,
    width=4,
    font=("arial", 30),
    bg="yellow",
    fg="black",
    relief=RAISED,
    borderwidth=3,
)

button6.grid(row=1, column=2)
button6.bind("<Button-1>", play)


# Third row

button7 = Button(
    frame2,
    text=" ",
    height=2,
    width=4,
    font=("arial", 30),
    bg="yellow",
    fg="black",
    relief=RAISED,
    borderwidth=3,
)

button7.grid(row=2, column=0)
button7.bind("<Button-1>", play)


button8 = Button(
    frame2,
    text=" ",
    height=2,
    width=4,
    font=("arial", 30),
    bg="yellow",
    fg="black",
    relief=RAISED,
    borderwidth=3,
)

button8.grid(row=2, column=1)
button8.bind("<Button-1>", play)


button9 = Button(
    frame2,
    text=" ",
    height=2,
    width=4,
    font=("arial", 30),
    bg="yellow",
    fg="black",
    relief=RAISED,
    borderwidth=3,
)

button9.grid(row=2, column=2)
button9.bind("<Button-1>", play)


# Restart button

restart_button = Button(
    frame2,
    text="Restart",
    height=1,
    width=10,
    font=("arial", 18),
    bg="green",
    fg="black",
    relief=RAISED,
    borderwidth=5,
    command=restart,
)

restart_button.grid(row=4, column=0, columnspan=3, pady=(20, 0))
# single_Player_button = Button(
#     frame2,
#     text="Single Player",
#     height=1,
#     width=10,
#     font=("arial", 18),
#     fg="black",
#     bg="orange",
#     relief=RAISED,
#     borderwidth=5,
# )
# single_Player_button.grid(row=5, column=1, columnspan=2)
# Keep all board buttons in one list
buttons_list = [
    button1,
    button2,
    button3,
    button4,
    button5,
    button6,
    button7,
    button8,
    button9,
]


root.mainloop()
