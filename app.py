from flask import Flask, render_template, request, session, redirect, url_for
import random
import os
from nltk.stem import PorterStemmer

app = Flask(__name__)
app.secret_key = "your_secret_key"

TOTAL_ROUNDS = 10
SENTENCES_FILE = "sentences.txt"

# Load sentences.txt
ALL_SENTENCES = []
if not os.path.exists(SENTENCES_FILE):
    raise FileNotFoundError(f"{SENTENCES_FILE} not found!")

with open(SENTENCES_FILE, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line and "|" in line:
            parts = line.split("|")
            if len(parts) != 3:
                continue  # skip malformed lines
            lesson, messy, answer = parts
            ALL_SENTENCES.append({
                "lesson": lesson.strip().lower(),
                "messy": messy.strip(),
                "answer": answer.strip()
            })

if not ALL_SENTENCES:
    raise ValueError("Error: sentences.txt is empty or incorrectly formatted!")

ps = PorterStemmer()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/start")
def start():
    session["round"] = 0
    session["score"] = 0
    session["round_order"] = random.sample(ALL_SENTENCES, k=min(TOTAL_ROUNDS, len(ALL_SENTENCES)))
    return redirect(url_for("game"))

@app.route("/game", methods=["GET", "POST"])
def game():
    round_num = session.get("round", 0)
    score = session.get("score", 0)
    round_order = session.get("round_order", [])

    if round_num >= TOTAL_ROUNDS or round_num >= len(round_order):
        return render_template("result.html", score=score, total=min(TOTAL_ROUNDS, len(round_order)))

    current_sentence = round_order[round_num]
    lesson = current_sentence["lesson"]
    messy = current_sentence["messy"]
    correct_answer = current_sentence["answer"]
    feedback = ""
    user_answer = ""

    # Prepare lesson-specific instructions and display
    instructions = ""
    display_messy = messy

    if lesson == "messy":
        lesson_name = "Messy"
        instructions = "Correct the messy sentence by fixing spelling, repeated letters, and contractions."
    elif lesson == "stem":
        lesson_name = "Stemming / Word Normalization"
        instructions = "Convert the words to their root/stem forms."
        # show messy as-is
    elif lesson == "replace":
        lesson_name = "Word Replacement"
        instructions = f"Replace the word(s) with the correct synonym."
    
    
    elif lesson == "unscramble":
        lesson_name = "Unscramble / Word Order"
        instructions = "Rearrange the words to form a correct sentence."
        words = messy.split()
    
        # Shuffle and ensure it looks different visually
        shuffled = words[:]
        max_attempts = 10
        attempt = 0
        while shuffled == words and attempt < max_attempts:
            random.shuffle(shuffled)
            attempt += 1

        # If still the same after max_attempts (all words identical?), swap first two words
        if shuffled == words and len(words) > 1:
            shuffled[0], shuffled[1] = shuffled[1], shuffled[0]

        display_messy = " ".join(shuffled)
    
    else:
        lesson_name = lesson.capitalize()
        instructions = ""

    if request.method == "POST":
        user_answer = request.form.get("answer", "").strip()
        is_correct = False

        if lesson == "stem":
            # stem each word and compare
            stem_user = " ".join([ps.stem(w) for w in user_answer.lower().split()])
            stem_correct = " ".join([ps.stem(w) for w in correct_answer.lower().split()])
            is_correct = stem_user == stem_correct
        elif lesson == "unscramble":
            # compare words ignoring order and capitalization
            user_words = user_answer.lower().split()
            correct_words = correct_answer.lower().split()
            is_correct = user_words == correct_words
        else:
            is_correct = user_answer.lower() == correct_answer.lower()

        if is_correct:
            feedback = "✅ Correct!"
            session["score"] = score + 1
        else:
            feedback = f"❌ Incorrect. Correct: {correct_answer}"

        session["round"] = round_num + 1

        return render_template(
            "game.html",
            round_num=round_num + 1,
            total_rounds=TOTAL_ROUNDS,
            score=session["score"],
            lesson=lesson_name,
            instructions=instructions,
            messy=display_messy,
            feedback=feedback,
            user_answer=""
        )

    return render_template(
        "game.html",
        round_num=round_num + 1,
        total_rounds=TOTAL_ROUNDS,
        score=score,
        lesson=lesson_name,
        instructions=instructions,
        messy=display_messy,
        feedback="",
        user_answer=""
    )

if __name__ == "__main__":
    app.run(debug=True)
