"""Flask website for the Word Scramble group project."""

import os
from flask import Flask, flash, redirect, render_template, request, session, url_for

from game_data import CATEGORY_ICONS, LEVELS, WORDS, get_random_word, scramble_word

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-this-development-key")
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"


def start_level(game: dict, level_index: int) -> None:
    """Set up the selected level and reset its three lives."""
    level_name = LEVELS[level_index]
    answer = get_random_word(game["category"], level_name)
    game["level_index"] = level_index
    game["level_name"] = level_name
    game["answer"] = answer
    game["scrambled"] = scramble_word(answer)
    game["lives"] = 3


@app.get("/")
def index():
    return render_template(
        "index.html",
        categories=WORDS.keys(),
        category_icons=CATEGORY_ICONS,
    )


@app.post("/start")
def start_game():
    category = request.form.get("category", "")
    if category not in WORDS:
        flash("Please choose one of the available categories.", "error")
        return redirect(url_for("index"))

    game = {
        "category": category,
        "score": 0,
        "status": "playing",
        "completed_levels": 0,
    }
    start_level(game, 0)
    session["game"] = game
    return redirect(url_for("game"))


@app.route("/game", methods=["GET", "POST"])
def game():
    game_state = session.get("game")
    if not game_state or game_state.get("status") != "playing":
        return redirect(url_for("index"))

    if request.method == "POST":
        guess = request.form.get("guess", "").strip().upper()
        if not guess:
            flash("Type your answer before submitting.", "warning")
            return redirect(url_for("game"))

        if guess == game_state["answer"]:
            game_state["score"] += 10
            game_state["completed_levels"] += 1
            current_index = game_state["level_index"]

            if current_index == len(LEVELS) - 1:
                game_state["status"] = "won"
                session["game"] = game_state
                return redirect(url_for("result"))

            next_index = current_index + 1
            start_level(game_state, next_index)
            session["game"] = game_state
            flash(
                f"Correct! You earned 10 points. The {LEVELS[next_index]} level is unlocked.",
                "success",
            )
            return redirect(url_for("game"))

        game_state["lives"] -= 1
        if game_state["lives"] <= 0:
            game_state["status"] = "lost"
            session["game"] = game_state
            return redirect(url_for("result"))

        session["game"] = game_state
        flash(f"Not quite! You have {game_state['lives']} {'life' if game_state['lives'] == 1 else 'lives'} left.", "error")
        return redirect(url_for("game"))

    return render_template(
        "game.html",
        game=game_state,
        levels=LEVELS,
        level_number=game_state["level_index"] + 1,
        category_icon=CATEGORY_ICONS.get(game_state["category"], "🎮"),
    )


@app.get("/result")
def result():
    game_state = session.get("game")
    if not game_state or game_state.get("status") not in {"won", "lost"}:
        return redirect(url_for("index"))
    return render_template("result.html", game=game_state)


@app.get("/new-game")
def new_game():
    session.pop("game", None)
    return redirect(url_for("index"))


@app.errorhandler(404)
def page_not_found(_error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    # Debug mode is useful while developing locally. Do not use it for deployment.
    app.run(debug=True)
