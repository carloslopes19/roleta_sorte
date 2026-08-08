import turtle
import random
import colorsys

screen = turtle.Screen()
screen.bgcolor("#1a1a2e")
screen.title("Giro da Garrafa - Dungeon Weapons")
screen.setup(720, 720)
screen.tracer(0)

R = 200
spinning = False

num_jogadores = int(screen.numinput(
    "Número de Jogadores",
    "Quantos jogadores? (2 a 6)",
    default=4, minval=2, maxval=6
))

def gerar_cores(n):
    cores = []
    for i in range(n):
        r, g, b = colorsys.hls_to_rgb(i / n, 0.55, 0.75)
        cores.append(f"#{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}")
    return cores

CORES = gerar_cores(num_jogadores)
NOMES = []
for i in range(num_jogadores):
    nome = screen.textinput(f"Jogador {i + 1}", f"Nome do Jogador {i + 1}:")
    NOMES.append(nome.strip() if nome and nome.strip() else f"Jogador {i + 1}")

step = 360 / num_jogadores
QUADRANTS = [(round(i * step), round((i + 1) * step), CORES[i], NOMES[i]) for i in range(num_jogadores)]

def draw_sector(start, end, fill_color):
    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(0, 0)
    t.setheading(start)
    t.pendown()
    t.color("#333333", fill_color)
    t.begin_fill()
    t.forward(R)
    t.left(90)
    steps = max(1, int((end - start) / 2))
    for _ in range(steps):
        t.circle(R, 2)
    t.goto(0, 0)
    t.end_fill()
    t.hideturtle()

for start, end, color, _ in QUADRANTS:
    draw_sector(start, end, color)

t = turtle.Turtle()
t.speed(0)
t.penup()
t.goto(0, -R)
t.pendown()
t.color("white")
t.width(4)
t.circle(R)
t.hideturtle()

div = turtle.Turtle()
div.speed(0)
div.penup()
div.goto(0, 0)
div.color("white")
div.width(2)
for i in range(num_jogadores):
    angle = i * step
    div.setheading(angle)
    div.pendown()
    div.forward(R)
    div.penup()
    div.goto(0, 0)
div.hideturtle()

d = 26
t = turtle.Turtle()
t.speed(0)
t.penup()
t.goto(0, -d)
t.pendown()
t.color("white", "#DC2626")
t.begin_fill()
t.goto(d, 0)
t.goto(0, d)
t.goto(-d, 0)
t.goto(0, -d)
t.end_fill()
t.hideturtle()

t = turtle.Turtle()
t.speed(0)
t.penup()
t.goto(0, -d)
t.pendown()
t.color("white")
t.width(2)
t.goto(d, 0)
t.goto(0, d)
t.goto(-d, 0)
t.goto(0, -d)
t.hideturtle()

bottle_coords = (
    (-12, -32), (12, -32),
    (10, -12), (6, 10),
    (5, 30), (-5, 30),
    (-6, 10), (-10, -12),
)
screen.register_shape("bottle", bottle_coords)

bottle = turtle.Turtle()
bottle.shape("bottle")
bottle.color("#FBBF24")
bottle.penup()
bottle.goto(0, 0)
bottle.setheading(90)

info = turtle.Turtle()
info.speed(0)
info.penup()
info.goto(0, -290)
info.color("white")
info.hideturtle()
info.write("Clique para girar a garrafa!", align="center", font=("Arial", 14, "normal"))

leg = turtle.Turtle()
leg.speed(0)
leg.penup()
leg.hideturtle()
y = 260
for i, (_, _, c, nome) in enumerate(QUADRANTS):
    leg.goto(-310, y)
    leg.dot(16, c)
    leg.goto(-290, y - 6)
    leg.color("white")
    leg.write(nome, align="left", font=("Arial", 11, "normal"))
    y -= 28

def get_weapon(angle):
    a = angle % 360
    for s, e, c, nome in QUADRANTS:
        if s <= a < e:
            return f"{nome} - Placeholder"
    return "Jogador 1 - Placeholder"

def animate_spin(step, total, start_angle, rotation):
    global spinning
    if step > total:
        spinning = False
        final = bottle.heading()
        weapon = get_weapon(final)
        info.clear()
        info.write(f"Resultado: {weapon}", align="center", font=("Arial", 18, "bold"))
        return
    progress = step / total
    eased = 1 - (1 - progress) ** 3
    angle = start_angle + rotation * eased
    bottle.setheading(angle)
    screen.update()
    screen.ontimer(lambda: animate_spin(step + 1, total, start_angle, rotation), 18)

def start_spin(x, y):
    global spinning
    if spinning:
        return
    spinning = True
    info.clear()
    info.write("Girando...", align="center", font=("Arial", 16, "bold"))
    start_angle = bottle.heading()
    rotation = random.uniform(1080, 2160)
    animate_spin(0, 90, start_angle, rotation)

screen.onclick(start_spin)
screen.update()
screen.mainloop()
