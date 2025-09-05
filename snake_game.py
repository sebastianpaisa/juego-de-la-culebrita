import curses
import random

def main(stdscr):
    # Configuración de la pantalla
    curses.curs_set(0)
    sh, sw = stdscr.getmaxyx()
    w = curses.newwin(sh, sw, 0, 0)
    w.keypad(1)
    w.timeout(100)

    # Inicialización de la serpiente
    snake_x = sw // 4
    snake_y = sh // 2
    snake = [
        [snake_y, snake_x],
        [snake_y, snake_x - 1],
        [snake_y, snake_x - 2]
    ]

    # Inicialización de la comida
    food = None
    while food is None:
        food = [random.randint(1, sh - 2), random.randint(1, sw - 2)]
        if food in snake:
            food = None
    w.addch(food[0], food[1], curses.ACS_PI)

    # Movimiento inicial
    key = curses.KEY_RIGHT

    while True:
        next_key = w.getch()
        key = key if next_key == -1 else next_key

        # Lógica del movimiento
        new_head = [snake[0][0], snake[0][1]]

        if key == curses.KEY_DOWN:
            new_head[0] += 1
        if key == curses.KEY_UP:
            new_head[0] -= 1
        if key == curses.KEY_LEFT:
            new_head[1] -= 1
        if key == curses.KEY_RIGHT:
            new_head[1] += 1

        # Insertar la nueva cabeza
        snake.insert(0, new_head)

        # Chequear si la serpiente come la comida
        if new_head == food:
            food = None
            while food is None:
                food = [random.randint(1, sh - 2), random.randint(1, sw - 2)]
                if food in snake:
                    food = None
            w.addch(food[0], food[1], curses.ACS_PI)
        else:
            tail = snake.pop()
            w.addch(tail[0], tail[1], ' ')

        # Dibujar la serpiente
        w.addch(new_head[0], new_head[1], curses.ACS_CKBOARD)

        # Lógica de fin de juego (chocar con la pared o con el cuerpo)
        if (new_head[0] in [0, sh - 1] or
                new_head[1] in [0, sw - 1] or
                new_head in snake[1:]):
            msg = "¡Fin del juego!"
            w.addstr(sh // 2, sw // 2 - len(msg) // 2, msg)
            w.nodelay(False)
            w.getch()
            break

# Iniciar el juego
curses.wrapper(main)