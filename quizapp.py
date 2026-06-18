import tkinter as tk
from tkinter import messagebox

# ================= WINDOW =================
root = tk.Tk()
root.title("Quiz Application")
root.geometry("800x600")
root.resizable(False, False)
root.configure(bg="#1e1e1e")

# ================= QUESTIONS =================
quiz_questions = [
    {
        "question": "What is the capital of France?",
        "options": ["Berlin", "Madrid", "Paris", "Rome"],
        "answer": "Paris"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Earth", "Mars", "Venus", "Jupiter"],
        "answer": "Mars"
    },
    {
        "question": "Who developed Python?",
        "options": ["Guido van Rossum", "Dennis Ritchie", "Bill Gates", "Mark Zuckerberg"],
        "answer": "Guido van Rossum"
    },
    {
        "question": "What is 12 + 8?",
        "options": ["18", "20", "22", "24"],
        "answer": "20"
    },
    {
        "question": "Which language is used for web styling?",
        "options": ["HTML", "CSS", "Python", "C++"],
        "answer": "CSS"
    },
    {
        "question": "What does CPU stand for?",
        "options": [
            "Central Processing Unit",
            "Computer Personal Unit",
            "Central Program Utility",
            "Control Processing Unit"
        ],
        "answer": "Central Processing Unit"
    },
    {
        "question": "Which ocean is the largest?",
        "options": ["Atlantic", "Indian", "Pacific", "Arctic"],
        "answer": "Pacific"
    },
    {
        "question": "What is the square root of 64?",
        "options": ["6", "7", "8", "9"],
        "answer": "8"
    },
    {
        "question": "Which animal is called the King of the Jungle?",
        "options": ["Tiger", "Lion", "Elephant", "Leopard"],
        "answer": "Lion"
    },
    {
        "question": "What is the boiling point of water?",
        "options": ["50°C", "75°C", "100°C", "120°C"],
        "answer": "100°C"
    },
    {
        "question": "Which continent is Nigeria in?",
        "options": ["Asia", "Europe", "Africa", "South America"],
        "answer": "Africa"
    },
    {
        "question": "What is 9 x 7?",
        "options": ["56", "63", "72", "81"],
        "answer": "63"
    },
    {
        "question": "Which device is used to input text into a computer?",
        "options": ["Monitor", "Keyboard", "Printer", "Speaker"],
        "answer": "Keyboard"
    },
    {
        "question": "Which gas do plants absorb?",
        "options": ["Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen"],
        "answer": "Carbon Dioxide"
    },
    {
        "question": "How many days are in a leap year?",
        "options": ["365", "366", "364", "367"],
        "answer": "366"
    },
    {
        "question": "What color do you get when you mix blue and yellow?",
        "options": ["Green", "Purple", "Orange", "Brown"],
        "answer": "Green"
    },
    {
        "question": "Which country invented pizza?",
        "options": ["France", "Italy", "USA", "Spain"],
        "answer": "Italy"
    }
,
    {
        "question": "What is the fastest land animal?",
        "options": ["Lion", "Tiger", "Cheetah", "Horse"],
        "answer": "Cheetah"
    },
    {
        "question": "Which organ pumps blood in the body?",
        "options": ["Lungs", "Brain", "Heart", "Kidney"],
        "answer": "Heart"
    },
    {
        "question": "What is 15 - 6?",
        "options": ["7", "8", "9", "10"],
        "answer": "9"
    },
    {
        "question": "Which planet is closest to the sun?",
        "options": ["Venus", "Mercury", "Earth", "Mars"],
        "answer": "Mercury"
    },
    {
        "question": "Which programming language is known for Android development?",
        "options": ["Java", "HTML", "PHP", "Swift"],
        "answer": "Java"
    },
    {
        "question": "How many continents are there?",
        "options": ["5", "6", "7", "8"],
        "answer": "7"
    },
    {
        "question": "What is the chemical symbol for water?",
        "options": ["H2O", "CO2", "NaCl", "O2"],
        "answer": "H2O"
    },
    {
        "question": "Which instrument measures temperature?",
        "options": ["Barometer", "Thermometer", "Speedometer", "Compass"],
        "answer": "Thermometer"
    },
    {
        "question": "What is the largest mammal?",
        "options": ["Elephant", "Blue Whale", "Shark", "Giraffe"],
        "answer": "Blue Whale"
    },
    {
        "question": "Which planet has rings?",
        "options": ["Mars", "Earth", "Saturn", "Mercury"],
        "answer": "Saturn"
    },
    {
        "question": "What is 100 ÷ 5?",
        "options": ["10", "15", "20", "25"],
        "answer": "20"
    },
    {
        "question": "Which part of the plant conducts photosynthesis?",
        "options": ["Root", "Stem", "Leaf", "Flower"],
        "answer": "Leaf"
    },
    {
        "question": "Which computer component stores data permanently?",
        "options": ["RAM", "CPU", "Hard Drive", "Monitor"],
        "answer": "Hard Drive"
    },
    {
        "question": "Which country has the largest population?",
        "options": ["India", "USA", "China", "Russia"],
        "answer": "India"
    },
    {
        "question": "What is the hardest natural substance?",
        "options": ["Gold", "Iron", "Diamond", "Silver"],
        "answer": "Diamond"
    },
    {
        "question": "Which organ helps humans breathe?",
        "options": ["Heart", "Lungs", "Liver", "Kidney"],
        "answer": "Lungs"
    },
    {
        "question": "What is 25 x 4?",
        "options": ["50", "75", "100", "125"],
        "answer": "100"
    },
    {
        "question": "Which planet is famous for its big red spot?",
        "options": ["Venus", "Mars", "Jupiter", "Saturn"],
        "answer": "Jupiter"
    },
    {
        "question": "Which language is primarily spoken in Brazil?",
        "options": ["Spanish", "Portuguese", "French", "English"],
        "answer": "Portuguese"
    },
    {
        "question": "How many hours are in one day?",
        "options": ["12", "18", "24", "36"],
        "answer": "24"
    },
    {
        "question": "Which is the smallest continent?",
        "options": ["Europe", "Australia", "Africa", "Asia"],
        "answer": "Australia"
    },
    {
        "question": "What is the main source of energy for Earth?",
        "options": ["Moon", "Wind", "Sun", "Water"],
        "answer": "Sun"
    },
    {
        "question": "Which animal is the tallest in the world?",
        "options": ["Elephant", "Camel", "Horse", "Giraffe"],
        "answer": "Giraffe"
    },
    {
        "question": "What is 81 ÷ 9?",
        "options": ["7", "8", "9", "10"],
        "answer": "9"
    },
    {
        "question": "Which blood type is known as the universal donor?",
        "options": ["A", "B", "AB", "O Negative"],
        "answer": "O Negative"
    },
    {
        "question": "Which part of the computer shows visual output?",
        "options": ["Keyboard", "CPU", "Monitor", "Mouse"],
        "answer": "Monitor"
    }
,
    {
        "question": "How many legs does a spider have?",
        "options": ["6", "8", "10", "12"],
        "answer": "8"
    },
    {
        "question": "Which gas do humans need to breathe?",
        "options": ["Carbon Dioxide", "Nitrogen", "Oxygen", "Hydrogen"],
        "answer": "Oxygen"
    },
    {
        "question": "What is the capital of Canada?",
        "options": ["Toronto", "Vancouver", "Ottawa", "Montreal"],
        "answer": "Ottawa"
    },
    {
        "question": "Which programming language is famous for data science?",
        "options": ["Python", "HTML", "CSS", "PHP"],
        "answer": "Python"
    },
    {
        "question": "What is the freezing point of water?",
        "options": ["0°C", "50°C", "100°C", "-10°C"],
        "answer": "0°C"
    },
    {
        "question": "Which shape has three sides?",
        "options": ["Square", "Rectangle", "Triangle", "Circle"],
        "answer": "Triangle"
    },
    {
        "question": "Which planet is called the Morning Star?",
        "options": ["Mercury", "Venus", "Mars", "Neptune"],
        "answer": "Venus"
    }
]

# ================= VARIABLES =================
current_question = 0
score = 0
selected_answer = tk.StringVar()

# ================= FRAMES =================
welcome_frame = tk.Frame(root, bg="#1e1e1e")
quiz_frame = tk.Frame(root, bg="#1e1e1e")
result_frame = tk.Frame(root, bg="#1e1e1e")

# ================= WELCOME SCREEN =================
welcome_title = tk.Label(
    welcome_frame,
    text="QUIZ APPLICATION",
    font=("Arial", 28, "bold"),
    bg="#1e1e1e",
    fg="white"
)

welcome_title.pack(pady=40)

welcome_text = tk.Label(
    welcome_frame,
    text="Test your knowledge and see your final score.",
    font=("Arial", 14),
    bg="#1e1e1e",
    fg="white"
)

welcome_text.pack(pady=10)

# ================= QUIZ SCREEN =================
question_counter = tk.Label(
    quiz_frame,
    text="",
    font=("Arial", 12, "bold"),
    bg="#1e1e1e",
    fg="#34c759"
)

question_counter.pack(pady=10)

progress_label = tk.Label(
    quiz_frame,
    text="Progress: 0%",
    font=("Arial", 12),
    bg="#1e1e1e",
    fg="white"
)

progress_label.pack()

question_label = tk.Label(
    quiz_frame,
    text="",
    font=("Arial", 16),
    wraplength=650,
    justify="center",
    bg="#1e1e1e",
    fg="white"
)

question_label.pack(pady=20)

options_frame = tk.Frame(
    quiz_frame,
    bg="#1e1e1e"
)

options_frame.pack(pady=10)

option_buttons = []

for i in range(4):

    rb = tk.Radiobutton(
        options_frame,
        text="",
        variable=selected_answer,
        value="",
        font=("Arial", 13),
        bg="#1e1e1e",
        fg="white",
        selectcolor="#3a3a3a",
        activebackground="#1e1e1e",
        activeforeground="white",
        anchor="w",
        width=40,
        justify="left"
    )

    rb.pack(anchor="w", pady=5)
    option_buttons.append(rb)

score_label = tk.Label(
    quiz_frame,
    text="Score: 0",
    font=("Arial", 14, "bold"),
    bg="#1e1e1e",
    fg="#34c759"
)

score_label.pack(pady=15)

# ================= RESULT SCREEN =================
result_title = tk.Label(
    result_frame,
    text="QUIZ COMPLETED",
    font=("Arial", 24, "bold"),
    bg="#1e1e1e",
    fg="white"
)

result_title.pack(pady=30)

result_score_label = tk.Label(
    result_frame,
    text="",
    font=("Arial", 16),
    bg="#1e1e1e",
    fg="white"
)

result_score_label.pack(pady=10)

result_remark_label = tk.Label(
    result_frame,
    text="",
    font=("Arial", 18, "bold"),
    bg="#1e1e1e",
    fg="#34c759"
)

result_remark_label.pack(pady=10)
# ================= FUNCTIONS =================

def show_quiz_screen():

    welcome_frame.pack_forget()
    result_frame.pack_forget()

    quiz_frame.pack(fill="both", expand=True)

    load_question()


def load_question():

    global current_question

    if current_question >= len(quiz_questions):
        show_result_screen()
        return

    q = quiz_questions[current_question]

    question_counter.config(
        text=f"Question {current_question + 1} of {len(quiz_questions)}"
    )

    progress = int(
        (current_question / len(quiz_questions)) * 100
    )

    progress_label.config(
        text=f"Progress: {progress}%"
    )

    question_label.config(
        text=q["question"]
    )

    selected_answer.set("")

    for i in range(4):

        option_buttons[i].config(
            text=q["options"][i],
            value=q["options"][i]
        )


def next_question():

    global current_question
    global score

    selected = selected_answer.get()

    if selected == "":
        messagebox.showwarning(
            "Answer Required",
            "Please select an answer."
        )
        return

    correct_answer = quiz_questions[current_question]["answer"]

    if selected == correct_answer:
        score += 1

    score_label.config(
        text=f"Score: {score}"
    )

    current_question += 1

    load_question()


def show_result_screen():

    quiz_frame.pack_forget()

    percentage = (
        score / len(quiz_questions)
    ) * 100

    if percentage >= 80:
        remark = "🏆 Excellent!"
    elif percentage >= 50:
        remark = "👍 Good Job!"
    else:
        remark = "📚 Keep Practicing!"

    result_score_label.config(
        text=(
            f"Final Score: {score}/{len(quiz_questions)}\n"
            f"Percentage: {percentage:.2f}%"
        )
    )

    result_remark_label.config(
        text=remark
    )

    result_frame.pack(
        fill="both",
        expand=True
    )


def restart_quiz():

    global current_question
    global score

    current_question = 0
    score = 0

    selected_answer.set("")

    score_label.config(
        text="Score: 0"
    )

    result_frame.pack_forget()

    show_quiz_screen()


# ================= BUTTONS =================

start_button = tk.Button(
    welcome_frame,
    text="START QUIZ",
    font=("Arial", 16, "bold"),
    bg="#007aff",
    fg="white",
    bd=0,
    width=18,
    height=2,
    command=show_quiz_screen
)

start_button.pack(pady=30)

next_button = tk.Button(
    quiz_frame,
    text="NEXT QUESTION",
    font=("Arial", 14, "bold"),
    bg="#007aff",
    fg="white",
    bd=0,
    width=18,
    height=2,
    command=next_question
)

next_button.pack(pady=20)

restart_button = tk.Button(
    result_frame,
    text="RESTART QUIZ",
    font=("Arial", 14, "bold"),
    bg="#34c759",
    fg="white",
    bd=0,
    width=18,
    height=2,
    command=restart_quiz
)

restart_button.pack(pady=20)

exit_button = tk.Button(
    result_frame,
    text="EXIT",
    font=("Arial", 14, "bold"),
    bg="#ff3b30",
    fg="white",
    bd=0,
    width=18,
    height=2,
    command=root.destroy
)

exit_button.pack(pady=10)

# ================= START APP =================

welcome_frame.pack(
    fill="both",
    expand=True
)

# ================= RUN =================

root.mainloop()