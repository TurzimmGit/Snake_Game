import curses
import os
import random
import time

HIGHSCORE_FILE = 'highscore.txt'

def game_loop(window, game_speed):
    curses.curs_set(0)
    window.border(0)
    snake = [
        [10, 15],
        [9, 15],
        [8, 15],
        [7, 15],
    ]
    fruit = get_new_fruit(window=window)
    current_direction = curses.KEY_DOWN
    snake_ate_fruit = False
    score = 0
    highscore = load_highscore()

    while True:
        draw_screen(window=window)
        draw_snake(snake=snake, window=window)
        draw_actor(actor=fruit, window=window, char=curses.ACS_DIAMOND)
        draw_score(window=window, score=score, highscore=highscore)
        direction = get_new_direction(window=window, timeout=game_speed)

        if direction is None:
            direction = current_direction
        if direction_is_opposite(direction=direction, current_direction=current_direction):
            direction = current_direction

        move_snake(snake=snake, direction=direction, snake_ate_fruit=snake_ate_fruit)
        current_direction = direction

        if snake_hit_border(snake=snake, window=window):
            break
        if snake_hit_itself(snake=snake):
            break
        if snake_hit_fruit(snake=snake, fruit=fruit):
            snake_ate_fruit = True
            fruit = get_new_fruit(window=window)
            score += 1
        else:
            snake_ate_fruit = False

    is_new_highscore = False
    if score > highscore:
        save_highscore(score)
        is_new_highscore = True

    finish_game(score=score, window=window, highscore=max(score, highscore), new=is_new_highscore)

def finish_game(score, window, highscore, new):
    height, width = window.getmaxyx()
    os.system('cls')
    game_over = 'Game Over!'
    your_score = f'Sua pontuação final foi de {score} pontos.'
    if new:
        high_score_line = f'NOVO HIGHSCORE: {score} pontos!'
    else:
        high_score_line = f'Highscore: {highscore} pontos.'

    y = height // 2 - 1
    x_game_over = (width - len(game_over)) // 2
    x_score = (width - len(your_score)) // 2
    x_highscore = (width - len(high_score_line)) // 2

    window.addstr(y, x_game_over, game_over)
    window.addstr(y + 1, x_highscore, high_score_line)
    window.addstr(y + 2, x_score, your_score)
    window.refresh()
    time.sleep(5)

def load_highscore():
    try:
        with open(HIGHSCORE_FILE, 'r') as f:
            return int(f.read())
    except:
        return 0

def save_highscore(score):
    with open(HIGHSCORE_FILE, 'w') as f:
        f.write(str(score))

def draw_score(window, score, highscore):
    height, width = window.getmaxyx()
    score_str = f'Pontuação: {score}'
    try:
        window.addstr(height - 1, 2, score_str)
    except curses.error:
        pass 

def direction_is_opposite(direction, current_direction):
    match direction:
        case curses.KEY_UP:
            return current_direction == curses.KEY_DOWN
        case curses.KEY_LEFT:
            return current_direction == curses.KEY_RIGHT
        case curses.KEY_DOWN:
            return current_direction == curses.KEY_UP
        case curses.KEY_RIGHT:
            return current_direction == curses.KEY_LEFT

def get_new_fruit(window):
    height, width = window.getmaxyx()
    return [random.randint(1, height - 2), random.randint(1, width - 2)]

def snake_hit_border(snake, window):
    head = snake[0]
    return actor_hit_border(actor=head, window=window)

def snake_hit_fruit(snake, fruit):
    return fruit in snake

def snake_hit_itself(snake):
    head = snake[0]
    return head in snake[1:]

def draw_screen(window):
    window.clear()
    window.border(0)

def draw_snake(snake, window):
    head = snake[0]
    draw_actor(actor=head, window=window, char="█")
    for body_part in snake[1:]:
        draw_actor(actor=body_part, window=window, char="▓")

def draw_actor(actor, window, char):
    try:
        window.addch(actor[0], actor[1], char)
    except curses.error:
        pass  

def get_new_direction(window, timeout):
    window.timeout(timeout)
    direction = window.getch()
    if direction in [curses.KEY_UP, curses.KEY_DOWN, curses.KEY_LEFT, curses.KEY_RIGHT]:
        return direction
    return None

def move_snake(snake, direction, snake_ate_fruit):
    head = snake[0].copy()
    move_actor(actor=head, direction=direction)
    snake.insert(0, head)
    if not snake_ate_fruit:
        snake.pop()

def move_actor(actor, direction):
    match direction:
        case curses.KEY_UP:
            actor[0] -= 1
        case curses.KEY_LEFT:
            actor[1] -= 1
        case curses.KEY_DOWN:
            actor[0] += 1
        case curses.KEY_RIGHT:
            actor[1] += 1

def actor_hit_border(actor, window):
    height, width = window.getmaxyx()
    return actor[0] <= 0 or actor[0] >= height - 1 or actor[1] <= 0 or actor[1] >= width - 1

def select_dificulty():
    difficulty = {
        '1': 1000,
        '2': 500,
        '3': 150,
        '4': 90,
        '5': 35,
    }
    while True:
        os.system('cls')
        print('''Dificuldade:
              1 - Bebê
              2 - Fácil
              3 - Médio
              4 - Difícil
              5 - Impossível''')
        answer = input('Selecione a dificuldade de 1-5\n')
        game_speed = difficulty.get(answer)
        if game_speed is not None:
            return game_speed
        print('ESCOLHA A DIFICULDADE DE 1-5!')

if __name__ == '__main__':
    curses.wrapper(game_loop, game_speed=select_dificulty())
