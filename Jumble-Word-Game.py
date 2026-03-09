import tkinter
import random
import tkinter.messagebox
screen = tkinter.Tk()
screen.geometry("600x600")
screen.title("Jumbled Word Game")
words = ["exaggerated","soliloquy","antidisestablishmentarianism","extraordinary","hydrogen","elephants","electricity"]
selectedWord = ""
score = 0
totalScore = 0
def jumble():
    global selectedWord
    selectedWord = random.choice(words)
    wordList = list(selectedWord)
    random.shuffle(wordList)
    scrambledWord = "".join(wordList)
    jumbledWord.config(text=scrambledWord)
def check():
    global selectedWord
    global score
    global totalScore
    word = wordEntry.get()
    if word == selectedWord :
        correctMessage = "Congratulations, your answer is correct!"
        messagebox = tkinter.messagebox.showinfo("Correct!",correctMessage)
        score +=1
        
    else :
        incorrectMessage = f"Incorrect, the correct answer was {word}"
        messagebox = tkinter.messagebox.showinfo("Incorrect",incorrectMessage)
    wordEntry.delete(0,tkinter.END)
    totalScore +=1
    scoreValue.config(text= f"{score}/{totalScore}")
    if word in words :
        words.remove(word)
    if len(words) == 0 and totalScore == score :
        winMessage = "Wow, you have guessed all the words! Well Done!"
        messagebox = tkinter.messagebox.showinfo("Winner!",winMessage)
    jumble()
    

title = tkinter.Label(text= "JUMBLED WORD GAME",font=("arial",20,"normal"))
jumbledWord= tkinter.Label()
scoreLabel = tkinter.Label(text="Score:")
scoreValue = tkinter.Label(text= "0/0")
wordEntry = tkinter.Entry(width=50)
checkButton = tkinter.Button(text="Check",width=20,height=5,font=("arial",20,"normal"),command=check)
jumble()

title.place(x=200,y=10)
jumbledWord.place(x=250,y=200)
scoreLabel.place(x=50,y=450)
scoreValue.place(x=90,y=450)
wordEntry.place(x=250,y=250)
checkButton.place(x=250,y=350)
screen.mainloop()