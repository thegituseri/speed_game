import pyglet
from pyglet.window import Window, key, mouse
from pyglet import shapes
import math
import random


game_over = False

win = Window(width=1200, height=800)
# pyglet.window.mouse.LEFT
batch = pyglet.graphics.Batch()

co_x1 = 0
co_y1 = 266
co_x2 = 1200
co_y2 = 266

width_line = 5
line1 = shapes.Line(co_x1, co_y1, co_x2, co_y2, width_line, color = (255, 215, 0), batch = batch)
line1.opacity = 250
line2 = shapes.Line(0, 532, 1200, 532, width_line, color = (255, 215, 0), batch = batch)
line2.opacity = 250

current_location = 2


square_1 = shapes.Rectangle(x=100, y=535, width=100, height=100, color=(80, 200, 120), batch=batch)
square_2 = shapes.Rectangle(x=100, y=269, width=100, height=100, color=(192,192,192), batch=batch)
square_3 = shapes.Rectangle(x=100, y=3, width=100, height=100, color=(192,192,192), batch=batch)

square_1.opacity = 255
square_2.opacity = 80
square_3.opacity = 80

obstacles = []
velocity = 600

def calc(value):
    return value*266+3

def generate_obstacles(line):
    sq = shapes.Rectangle(x=1200, y=line, width=100, height=100, color=(128, 0, 0), batch=batch)
    obstacles.append(sq)

def find_line():
    if game_over:
        return
    line = random.randint(0,2) * 266 + 3
    condition = 0
    for obs in obstacles:
        if calc(abs(line-1)) == obs.y and obs.x>=1100:
            condition = condition + 1
        if calc(abs(line-2)) == obs.y and obs.x >= 1100:
            condition = condition + 1
    if condition >= 2:
        return
    generate_obstacles(line)


def check_game_over(dt):
    global game_over
    for obs in obstacles:
        if current_location*266+3 == obs.y and obs.x < 200 and obs.x > 0:
            game_over = True

score = 0

def update_velocity(dt):
    global score
    global game_over
    if game_over:
        return

    for obs in obstacles[:]:
        obs.x = obs.x - velocity * dt
        if obs.x < -100:
            obstacles.remove(obs)
            score = score + 1



def update_all(dt):
    global game_over
    check_game_over(dt)
    update_velocity(dt)


@win.event
def on_key_press(symbol, modifiers):
    global current_location
    if symbol == key._1:
        current_location = 2
        square_1.opacity = 255
        square_2.opacity = 100
        square_3.opacity = 100
        square_1.color = (80, 200, 120)
        square_2.color = (192,192,192)
        square_3.color = (192,192,192)
    elif symbol == key._2:
        current_location = 1
        square_1.opacity = 100
        square_2.opacity = 255
        square_3.opacity = 100
        square_1.color = (192,192,192)
        square_2.color = (80,200,120)
        square_3.color = (192,192,192)
    elif symbol == key._3:
        current_location = 0
        square_1.opacity = 100
        square_2.opacity = 100
        square_3.opacity = 255
        square_1.color = (192,192,192)
        square_2.color = (192,192,192)
        square_3.color = (80, 200, 120)

pyglet.clock.schedule_interval(update_all, 1/40.0)

def my_function(dt):
    find_line()
    next_interval = random.uniform(0.2, 0.5)
    pyglet.clock.schedule_once(my_function, next_interval)

initial_interval = random.uniform(0.2, 0.5)
pyglet.clock.schedule_once(my_function, initial_interval)

game_over_label = pyglet.text.Label(
    'GAME OVER',
    font_name='Arial',
    font_size=48,
    x=win.width // 2, y=win.height // 2,
    anchor_x='center', anchor_y='center',
    color=(255, 0, 0, 255)
)

score_label = pyglet.text.Label(
    f'Score: {score}',
    font_name='Arial',
    font_size=40,
    x=1050, y=760,
    anchor_x='center', anchor_y='center',
    color=(0, 128, 128, 255)
)

@win.event
def on_draw():
    win.clear()
    batch.draw()
    score_label.text = f'Score: {score}'
    score_label.draw()
    if game_over:
        game_over_label.draw()

pyglet.app.run()