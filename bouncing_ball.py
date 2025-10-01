from ursina import *
from ursina.shaders import lit_with_shadows_shader

app = Ursina()

floor = Entity(
    model='plane',
    scale=(10, 1, 10),
    color=color.green,
    collider='box',
    shader=lit_with_shadows_shader
)

ball = Entity(
    model='sphere',
    color=color.red,
    scale=0.5,
    position=(0, 5, 0),
    collider='sphere',
    shader=lit_with_shadows_shader
)

sunlight = DirectionalLight(shadows=True)
sunlight.look_at(Vec3(1, -1, -1))

camera = EditorCamera()
camera.rotation_x = 30
camera.y = 10
camera.z = -20

ball_y_speed = 0
g = -9.8
bounce_strength = -0.7

def update():
    global ball_y_speed
    ball_y_speed += g * time.dt
    ball.y += ball_y_speed * time.dt
    if ball.y <= 0.25:
        ball.y = 0.25
        ball_y_speed *= bounce_strength
    if held_keys['space']:
        ball.y = 5
        ball_y_speed = 0

def input(key):
    global ball_y_speed
    if key == 'left mouse down' and ball.hovered:
        ball.y = 5
        ball_y_speed = 0

app.run()
