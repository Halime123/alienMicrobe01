from graphics import *

"""
Students wouldn't need to use a randomizer or a list of different colors for their code.
This solution is built to be ran multiple times in order to see different looking microbes.
"""
import random

colors = ["crimson", "orchid", "palegreen", "dodgerblue", "black", "cornsilk", "salmon", "cadetblue", "pink", "violet",
          "magenta", "lime", "mintcream"]


# define your function here
def alien_microbe():
    # background
    bg = Rectangle( get_width(), get_height() )
    bg.set_position( 0, 0 )
    bg.set_color( "gainsboro" )
    add( bg )

    # base of the microbe
    base = Circle( 100 )
    base.set_position( get_width() / 2, get_height() / 2 )
    base.set_color( random.choice( colors ) )
    add( base )

    # surface circle details
    circle_x = random.randint( 150, 250 )
    circle_y = random.randint( 150, 250 )
    outer_circle_color = random.choice( colors )
    inner_circle_color = random.choice( colors )

    for i in range( 25 ):
        # outer circle (border)
        outer_circle = Circle( 10 )
        circle_x = random.randint( 150 + i, 250 + i )
        circle_y = random.randint( 150 + i, 300 + i )
        outer_circle.set_position( circle_x, circle_y )
        outer_circle.set_color( outer_circle_color )
        add( outer_circle )

        # inner circle
        inner_circle = Circle( 5 )
        inner_circle.set_position( circle_x, circle_y )
        inner_circle.set_color( inner_circle_color )
        add( inner_circle )


alien_microbe()

# ----------------------Advanced Solution---------------------------
# import random
# import math

# def alien_microbe():
#     set_size(500,500)
#     petri = Circle(150)
#     petri.set_color("gray")
#     petri.set_position(250, 250)
#     add(petri)

#     for j in range(50):
#         r = 150 * math.sqrt(random.random()) - 10
#         theta = random.random() * 2 * math.pi
#         x = 250 + r * math.cos(theta)
#         y = 250 + r * math.sin(theta)
#         microbe = Circle(10)
#         microbe.set_color("orange")
#         microbe.set_position(x,y)
#         add(microbe)


# alien_microbe()