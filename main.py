import colorgram
import turtle as t
from turtle import Screen
import random

DOT_SIZE = 20
GAP = 20
MATRIX_SIZE = 400
ROWS = 3
COLUMNS = 7


def read_colors(num_of_colors):
    """
    Extract a given number of dominant colors from an image file.

    Args:
        num_of_colors (int): Number of colors to extract from the image.

    Returns:
        list: A list of RGB color tuples.
    """
    colors_list_raw = colorgram.extract("image.jpg", num_of_colors)
    colors = []

    for color_raw in colors_list_raw:
        colors.append(color_raw.rgb)

    return colors


def draw_dot(turtle, size, color):
    """
    Draw a single colored dot using the provided turtle.

    Args:
        turtle (turtle.Turtle): Turtle object used for drawing.
        size (int): Diameter of the dot.
        color (tuple): RGB color tuple.
    """
    turtle.pendown()
    turtle.dot(size, color)
    turtle.penup()


def init_turtle(t):
    """
    Initialize the turtle screen and configure the drawing turtle.

    Args:
        t (module): The turtle module.

    Returns:
        tuple: (Screen object, configured Turtle object)
    """
    screen = Screen()
    screen.title("Dots")
    t.colormode(255)

    my_turtle = t.Turtle()
    my_turtle.hideturtle()
    my_turtle.speed("fastest")
    my_turtle.penup()

    # Move turtle to bottom-left starting position
    my_turtle.setheading(225)
    my_turtle.forward(MATRIX_SIZE / 2)
    my_turtle.setheading(0)

    return screen, my_turtle


def draw_matrix(my_turtle, gap, dot_size, colors_list, rows, columns):
    """
    Draw a matrix of colored dots.

    Args:
        my_turtle (turtle.Turtle): Turtle used for drawing.
        gap (int): Space between dots.
        dot_size (int): Diameter of each dot.
        colors_list (list): List of RGB color tuples.
        rows (int): Number of rows.
        columns (int): Number of columns.
    """
    for i in range(rows):
        for _ in range(columns):
            draw_dot(my_turtle, dot_size, random.choice(colors_list))
            my_turtle.forward(dot_size + gap)

        my_turtle.setheading(90)
        my_turtle.forward(dot_size + gap)
        my_turtle.setheading(180)
        my_turtle.forward(columns * (dot_size + gap))
        my_turtle.setheading(0)


def main():
    """
    Main program execution:
    - Initializes turtle
    - Extracts colors from image
    - Draws a matrix of colored dots
    - Waits for user click to exit
    """
    screen, my_turtle = init_turtle(t)

    colors_list = read_colors(30)
    draw_matrix(my_turtle, GAP, DOT_SIZE, colors_list, ROWS, COLUMNS)

    screen.exitonclick()


main()