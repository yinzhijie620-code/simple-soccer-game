import curses
import random
import time


def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.timeout(50)

    height, width = stdscr.getmaxyx()
    field_left = 3
    field_right = width - 4
    field_top = 2
    field_bottom = height - 3

    if field_right - field_left < 20 or field_bottom - field_top < 10:
        stdscr.clear()
        stdscr.addstr(0, 0, "ターミナルをもっと大きくしてください")
        stdscr.refresh()
        stdscr.getch()
        return

    player_x = field_left + (field_right - field_left) // 2
    player_y = (field_top + field_bottom) // 2
    ball_x = player_x
    ball_y = player_y

    ball_dx = 0
    ball_dy = 0
    score_left = 0
    score_right = 0

    while True:
        key = stdscr.getch()

        if key in (ord("q"), 27):
            break

        if key in (ord("w"), curses.KEY_UP) and player_y > field_top:
            player_y -= 1
        if key in (ord("s"), curses.KEY_DOWN) and player_y < field_bottom:
            player_y += 1
        if key in (ord("a"), curses.KEY_LEFT) and player_x > field_left:
            player_x -= 1
        if key in (ord("d"), curses.KEY_RIGHT) and player_x < field_right:
            player_x += 1

        if key == ord(" "):
            dx = ball_x - player_x
            dy = ball_y - player_y
            if abs(dx) <= 2 and abs(dy) <= 2:
                ball_dx = 1 if player_x < ball_x else -1
                ball_dy = 1 if player_y < ball_y else -1

        ball_x += ball_dx
        ball_y += ball_dy

        if ball_y <= field_top:
            ball_dy = 1
        if ball_y >= field_bottom:
            ball_dy = -1

        if ball_x <= field_left:
            if field_top + 2 <= ball_y <= field_bottom - 2:
                score_right += 1
                ball_x = (field_left + field_right) // 2
                ball_y = (field_top + field_bottom) // 2
                ball_dx = random.choice([-1, 1])
                ball_dy = 0
            else:
                ball_dx = 1

        if ball_x >= field_right:
            if field_top + 2 <= ball_y <= field_bottom - 2:
                score_left += 1
                ball_x = (field_left + field_right) // 2
                ball_y = (field_top + field_bottom) // 2
                ball_dx = random.choice([-1, 1])
                ball_dy = 0
            else:
                ball_dx = -1

        stdscr.clear()

        stdscr.addstr(0, 2, f"あなた {score_left} - {score_right} 相手")
        stdscr.addstr(0, max(2, width - 20), "WASD移動 / Spaceシュート / Q終了")

        for x in range(field_left, field_right + 1):
            stdscr.addch(field_top, x, "-")
            stdscr.addch(field_bottom, x, "-")
        for y in range(field_top, field_bottom + 1):
            stdscr.addch(y, field_left, "|")
            stdscr.addch(y, field_right, "|")

        center_x = (field_left + field_right) // 2
        for y in range(field_top + 1, field_bottom):
            stdscr.addch(y, center_x, "|")

        stdscr.addch(player_y, player_x, "P")
        stdscr.addch(ball_y, ball_x, "o")
        stdscr.refresh()

        time.sleep(0.03)


if __name__ == "__main__":
    curses.wrapper(main)
