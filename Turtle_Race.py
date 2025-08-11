from turtle import Turtle, Screen
import random

# Initialize the game window
window = Screen()
window.title("TURTLES RACE")
window.setup(width=600, height=400)

# Define game constants
colors = ("red", "blue", "green")  # Available turtle colors
y_positions = (-70, 0, 70)  # Starting Y positions for each turtle

# List to store all turtle objects
turtles = []

# Get user's bet on which turtle will win
user_bet = window.textinput(
    title="Choose your bet",
    prompt="Guess the winner:\nType a color: Red, Blue or Green",
)

# If user clicks Cancel or closes the dialog, exit
if user_bet is None:
    window.bye()  # Close the window immediately

# Validate user bet
valid_bet = False
while not valid_bet:
    if user_bet.lower() not in colors:
        error_turtle = Turtle()
        error_turtle.hideturtle()
        error_turtle.penup()
        error_turtle.goto(0, 100)
        error_turtle.color("red")
        error_turtle.write(
            "Invalid value, try again", align="center", font=("Arial", 16, "normal")
        )
        window.update()
        window.ontimer(lambda: error_turtle.clear(), 1000)
        user_bet = window.textinput(
            title="Choose your bet",
            prompt="Guess the winner:\nType a color: Red, Blue or Green",
        )
    else:
        valid_bet = True

# Create and setup three racing turtles
for i in range(3):
    # Create a new turtle with turtle shape
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[i])  # Set turtle color
    new_turtle.penup()  # Lift pen to avoid drawing lines
    new_turtle.goto(x=-280, y=y_positions[i])  # Position turtle at starting line
    turtles.append(new_turtle)  # Add turtle to the list


def race_turtle():
    """
    Main game loop that handles the turtle race.
    Each turtle moves forward by a random distance until one reaches the finish line.
    """
    is_race_on = True

    while is_race_on:
        for turtle in turtles:
            # Check if turtle has reached the finish line (x > 280)
            if turtle.xcor() > 280:
                is_race_on = False
                winning_color = turtle.pencolor()  # Get the winning turtle's color
                display_result(winning_color == user_bet)  # Check if user won
                break
            else:
                # Move turtle forward by random distance (1-5 pixels)
                turtle.fd(random.randint(1, 5))


def display_result(is_winner):
    """
    Display the game result to the user.

    Args:
        is_winner (bool): True if user's bet was correct, False otherwise
    """
    # Create a turtle for displaying text
    result_turtle = Turtle()
    result_turtle.hideturtle()  # Hide the turtle cursor
    result_turtle.penup()  # Lift pen to avoid drawing
    result_turtle.goto(0, 0)  # Position at center of screen
    result_turtle.pendown()  # Put pen down for writing

    if is_winner:
        # User won - display green background and winning message
        window.bgcolor("dark green")
        result_turtle.color("white")
        result_turtle.write("You Win!", align="center", font=("Arial", 28, "normal"))
    else:
        # User lost - display red background and losing message
        window.bgcolor("medium violet red")
        result_turtle.color("white")
        result_turtle.write("You Lose!", align="center", font=("Arial", 28, "normal"))


# Start the race
race_turtle()

# Keep the window open until user clicks
window.exitonclick()
