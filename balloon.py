from random import randint
import os
import pygame

WIDTH = 800
HEIGHT = 600

# --- Scale Balloon Image ---
balloon_img = pygame.image.load("images/balloon.png")  # original balloon
balloon_img = pygame.transform.scale(balloon_img, (60, 80))  # resize to smaller size
pygame.image.save(balloon_img, "images/balloon_small.png")  # save as new file

# --- Actors ---
balloon = Actor("balloon_small")
balloon.pos = 400, 300

bird = Actor("bird-up")
bird.pos = randint(800, 1600), randint(10, 200)

house = Actor("house")
house.pos = randint(800, 1600), 460

tree = Actor("tree")
tree.pos = randint(800, 1600), 450

# --- Game Variables ---
bird_up = True
up = False
game_over = False
score = 0
number_of_updates = 0
scores = []
time_left = 60   # countdown timer (starts at 60s)
you_win = False
player_name = ""
entering_name = False   # whether we are typing name


def update_high_scores():
    global scores

    filename = os.path.join(os.getcwd(), "high-scores.txt")

    # Read old scores
    try:
        with open(filename, "r") as file:
            lines = file.readlines()
            scores = []
            for line in lines:
                line = line.strip()
                if not line:   # skip empty lines
                    continue
                if "," not in line:  # skip bad lines
                    continue
                name, val = line.split(",", 1)
                try:
                    scores.append((name, int(val)))
                except ValueError:
                    continue  # skip invalid numbers
    except FileNotFoundError:
        scores = []

    # Add current score if name exists
    if player_name != "":
        scores.append((player_name, score))

    # Sort by score (descending) and keep top 5
    scores = sorted(scores, key=lambda x: x[1], reverse=True)[:5]

    # Save back
    with open(filename, "w") as file:
        for name, val in scores:
            file.write(f"{name},{val}\n")


def display_high_scores():
    if you_win:
        screen.draw.text("YOU WIN!", center=(400, 150), fontsize=60, color="green")
    else:
        screen.draw.text("GAME OVER", center=(400, 150), fontsize=60, color="red")

    # If won, and name entry is open
    if you_win and entering_name:
        screen.draw.text("Enter Your Name:", center=(400, 250), color="black", fontsize=40)
        screen.draw.text(player_name + "_", center=(400, 300), color="blue", fontsize=40)
        return  # only show name input screen

    screen.draw.text("HIGH SCORES", center=(400, 220), color="black", fontsize=40)
    y = 280
    for i, (name, high_score) in enumerate(scores, start=1):
        text = f"{i}. {name} - {high_score}"
        screen.draw.text(text, center=(400, y), color="black", fontsize=30)
        y += 35

    screen.draw.text("Press SPACE to restart", center=(400, 500), color="blue")


def draw():
    screen.blit("background", (0, 0))
    if not game_over:
        balloon.draw()
        bird.draw()
        house.draw()
        tree.draw()
        screen.draw.text("Score: " + str(score), (700, 5), color="black")

        # Show countdown timer
        if time_left > 0:
            screen.draw.text("Time: " + str(time_left) + "s", (700, 25), color="black")
    else:
        display_high_scores()


def on_mouse_down():
    global up
    if not game_over:
        up = True
        balloon.y -= 50


def on_mouse_up():
    global up
    if not game_over:
        up = False


def flap():
    global bird_up
    if bird_up:
        bird.image = "bird-down"
        bird_up = False
    else:
        bird.image = "bird-up"
        bird_up = True


def on_key_down(key):
    global game_over, score, balloon, bird, house, tree, time_left
    global you_win, player_name, entering_name

    if game_over:
        if you_win and entering_name:
            # --- Name entry mode ---
            if key.name == "RETURN":
                entering_name = False
                update_high_scores()
            elif key.name == "BACKSPACE":
                player_name = player_name[:-1]
            elif len(key.name) == 1:  # letter or number
                if len(player_name) < 10:  # limit length
                    player_name += key.name.upper()
        elif key == keys.SPACE and not entering_name:
            # --- Restart game ---
            game_over = False
            you_win = False
            score = 0
            time_left = 60
            player_name = ""
            balloon.pos = (400, 300)
            bird.pos = (randint(800, 1600), randint(10, 200))
            house.pos = (randint(800, 1600), 460)
            tree.pos = (randint(800, 1600), 450)


def update():
    global game_over, score, number_of_updates, you_win

    if not game_over:
        if not up:
            balloon.y += 1

        if bird.x > 0:
            bird.x -= 4
            if number_of_updates == 9:
                flap()
                number_of_updates = 0
            else:
                number_of_updates += 1
        else:
            bird.x = randint(800, 1600)
            bird.y = randint(10, 200)
            score += 1
            number_of_updates = 0

        if house.right > 0:
            house.x -= 2
        else:
            house.x = randint(800, 1600)
            score += 1

        if tree.right > 0:
            tree.x -= 2
        else:
            tree.x = randint(800, 1600)
            score += 1

        if balloon.top < 0 or balloon.bottom > 560:
            game_over = True
            you_win = False
            update_high_scores()

        if balloon.colliderect(bird) or balloon.colliderect(house) or balloon.colliderect(tree):
            game_over = True
            you_win = False
            update_high_scores()


# --- Timer function (runs every second) ---
def tick():
    global time_left, game_over, you_win, entering_name
    if not game_over:
        if time_left > 0:
            time_left -= 1
        if time_left == 0:   # reached limit → win
            game_over = True
            you_win = True
            entering_name = True   # ask for player name


# Schedule the tick() every second
clock.schedule_interval(tick, 1.0)

# --- Load highscores once at start so display works immediately ---
update_high_scores()
from random import randint
import os
import pygame

WIDTH = 800
HEIGHT = 600

# --- Scale Balloon Image ---
balloon_img = pygame.image.load("images/balloon.png")  # original balloon
balloon_img = pygame.transform.scale(balloon_img, (60, 80))  # resize to smaller size
pygame.image.save(balloon_img, "images/balloon_small.png")  # save as new file

# --- Actors ---
balloon = Actor("balloon_small")
balloon.pos = 400, 300

bird = Actor("bird-up")
bird.pos = randint(800, 1600), randint(10, 200)

house = Actor("house")
house.pos = randint(800, 1600), 460

tree = Actor("tree")
tree.pos = randint(800, 1600), 450

# --- Game Variables ---
bird_up = True
up = False
game_over = False
score = 0
number_of_updates = 0
scores = []
time_left = 60   # countdown timer (starts at 60s)
you_win = False
player_name = ""
entering_name = False   # whether we are typing name


def update_high_scores():
    global scores

    filename = os.path.join(os.getcwd(), "high-scores.txt")

    # Read old scores
    try:
        with open(filename, "r") as file:
            lines = file.readlines()
            scores = []
            for line in lines:
                line = line.strip()
                if not line:   # skip empty lines
                    continue
                if "," not in line:  # skip bad lines
                    continue
                name, val = line.split(",", 1)
                try:
                    scores.append((name, int(val)))
                except ValueError:
                    continue  # skip invalid numbers
    except FileNotFoundError:
        scores = []

    # Add current score if name exists
    if player_name != "":
        scores.append((player_name, score))

    # Sort by score (descending) and keep top 5
    scores = sorted(scores, key=lambda x: x[1], reverse=True)[:5]

    # Save back
    with open(filename, "w") as file:
        for name, val in scores:
            file.write(f"{name},{val}\n")


def display_high_scores():
    if you_win:
        screen.draw.text("YOU WIN!", center=(400, 150), fontsize=60, color="green")
    else:
        screen.draw.text("GAME OVER", center=(400, 150), fontsize=60, color="red")

    # If won, and name entry is open
    if you_win and entering_name:
        screen.draw.text("Enter Your Name:", center=(400, 250), color="black", fontsize=40)
        screen.draw.text(player_name + "_", center=(400, 300), color="blue", fontsize=40)
        return  # only show name input screen

    screen.draw.text("HIGH SCORES", center=(400, 220), color="black", fontsize=40)
    y = 280
    for i, (name, high_score) in enumerate(scores, start=1):
        text = f"{i}. {name} - {high_score}"
        screen.draw.text(text, center=(400, y), color="black", fontsize=30)
        y += 35

    screen.draw.text("Press SPACE to restart", center=(400, 500), color="blue")


def draw():
    screen.blit("background", (0, 0))
    if not game_over:
        balloon.draw()
        bird.draw()
        house.draw()
        tree.draw()
        screen.draw.text("Score: " + str(score), (700, 5), color="black")

        # Show countdown timer
        if time_left > 0:
            screen.draw.text("Time: " + str(time_left) + "s", (700, 25), color="black")
    else:
        display_high_scores()


def on_mouse_down():
    global up
    if not game_over:
        up = True
        balloon.y -= 50


def on_mouse_up():
    global up
    if not game_over:
        up = False


def flap():
    global bird_up
    if bird_up:
        bird.image = "bird-down"
        bird_up = False
    else:
        bird.image = "bird-up"
        bird_up = True


def on_key_down(key):
    global game_over, score, balloon, bird, house, tree, time_left
    global you_win, player_name, entering_name

    if game_over:
        if you_win and entering_name:
            # --- Name entry mode ---
            if key.name == "RETURN":
                entering_name = False
                update_high_scores()
            elif key.name == "BACKSPACE":
                player_name = player_name[:-1]
            elif len(key.name) == 1:  # letter or number
                if len(player_name) < 10:  # limit length
                    player_name += key.name.upper()
        elif key == keys.SPACE and not entering_name:
            # --- Restart game ---
            game_over = False
            you_win = False
            score = 0
            time_left = 60
            player_name = ""
            balloon.pos = (400, 300)
            bird.pos = (randint(800, 1600), randint(10, 200))
            house.pos = (randint(800, 1600), 460)
            tree.pos = (randint(800, 1600), 450)


def update():
    global game_over, score, number_of_updates, you_win

    if not game_over:
        if not up:
            balloon.y += 1

        if bird.x > 0:
            bird.x -= 4
            if number_of_updates == 9:
                flap()
                number_of_updates = 0
            else:
                number_of_updates += 1
        else:
            bird.x = randint(800, 1600)
            bird.y = randint(10, 200)
            score += 1
            number_of_updates = 0

        if house.right > 0:
            house.x -= 2
        else:
            house.x = randint(800, 1600)
            score += 1

        if tree.right > 0:
            tree.x -= 2
        else:
            tree.x = randint(800, 1600)
            score += 1

        if balloon.top < 0 or balloon.bottom > 560:
            game_over = True
            you_win = False
            update_high_scores()

        if balloon.colliderect(bird) or balloon.colliderect(house) or balloon.colliderect(tree):
            game_over = True
            you_win = False
            update_high_scores()


# --- Timer function (runs every second) ---
def tick():
    global time_left, game_over, you_win, entering_name
    if not game_over:
        if time_left > 0:
            time_left -= 1
        if time_left == 0:   # reached limit → win
            game_over = True
            you_win = True
            entering_name = True   # ask for player name


# Schedule the tick() every second
clock.schedule_interval(tick, 1.0)

# --- Load highscores once at start so display works immediately ---
update_high_scores()
