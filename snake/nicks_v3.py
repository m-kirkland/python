from collections import deque
import random

import pygame

pygame.init()

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
GRID_SIZE = 20

PLAY_LEFT = 120
PLAY_RIGHT = 480
PLAY_TOP = 100
PLAY_BOTTOM = 480

FPS = 120
BASE_MOVE_INTERVAL_MS = 90
RESTART_DELAY_MS = 650
SPEED_MIN = 1
SPEED_MAX = 50

BG_COLOR = "black"
GRID_COLOR = "white"
SNAKE_COLOR = "red"
FRUIT_COLOR = "green"
SCORE_COLOR = "white"
HIGHSCORE_COLOR = "yellow"
MESSAGE_COLOR = "orange"
SLIDER_TRACK_BG_COLOR = (60, 60, 60)
SLIDER_TRACK_FILL_COLOR = (30, 120, 90)
SLIDER_KNOB_COLOR = (225, 225, 225)
SLIDER_KNOB_DRAG_COLOR = (255, 255, 255)


class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        head = (PLAY_LEFT, PLAY_TOP + GRID_SIZE)
        self.body = [head, (head[0], head[1] - GRID_SIZE)]
        self.direction = (0, GRID_SIZE)

    @property
    def head(self):
        return self.body[0]

    @property
    def tail(self):
        return self.body[-1]

    @property
    def score(self):
        return max(0, len(self.body) - 2)

    def move(self, new_direction, grow=False):
        if len(self.body) > 1:
            reverse_dir = (-self.direction[0], -self.direction[1])
            if new_direction == reverse_dir:
                new_direction = self.direction

        self.direction = new_direction
        x, y = self.head
        dx, dy = self.direction
        new_head = (x + dx, y + dy)

        self.body.insert(0, new_head)
        if not grow:
            self.body.pop()

    def collides_self(self):
        return self.head in self.body[1:]

    def draw(self, screen):
        for x, y in self.body:
            pygame.draw.rect(screen, SNAKE_COLOR, (x, y, GRID_SIZE, GRID_SIZE))


class Fruit:
    def __init__(self):
        self.position = None

    def respawn(self, occupied_cells, board_cells):
        free_cells = [cell for cell in board_cells if cell not in occupied_cells]
        self.position = random.choice(free_cells) if free_cells else None

    def draw(self, screen):
        if self.position is None:
            return
        pygame.draw.rect(screen, FRUIT_COLOR, (*self.position, GRID_SIZE, GRID_SIZE))


class Game:
    def __init__(self):
        self.running = True
        self.game_running = True
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 30)
        self.small_font = pygame.font.Font(None, 26)
        self.big_font = pygame.font.Font(None, 36)
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake AI")

        self.board_cells = [
            (x, y)
            for x in range(PLAY_LEFT, PLAY_RIGHT, GRID_SIZE)
            for y in range(PLAY_TOP, PLAY_BOTTOM, GRID_SIZE)
        ]

        self.snake = Snake()
        self.fruit = Fruit()
        self.fruit.respawn(set(self.snake.body), self.board_cells)

        self.path_queue = []
        self.highscore = 0
        self.last_move_time = pygame.time.get_ticks()
        self.round_end_time = 0
        self.steps_since_last_fruit = 0
        self.speed_multiplier = 1
        self.slider_dragging = False
        self.slider_track_rect = pygame.Rect(PLAY_LEFT, 50, 220, 6)
        self.slider_knob_radius = 10
        self.slider_knob_x = self.speed_to_slider_x(self.speed_multiplier)

    def current_move_interval(self):
        return max(1.0, BASE_MOVE_INTERVAL_MS / self.speed_multiplier)

    def speed_to_slider_x(self, speed):
        span = self.slider_track_rect.width
        ratio = (speed - SPEED_MIN) / (SPEED_MAX - SPEED_MIN)
        return int(self.slider_track_rect.left + ratio * span)

    def slider_x_to_speed(self, slider_x):
        clamped_x = max(self.slider_track_rect.left, min(self.slider_track_rect.right, slider_x))
        ratio = (clamped_x - self.slider_track_rect.left) / self.slider_track_rect.width
        speed = round(SPEED_MIN + ratio * (SPEED_MAX - SPEED_MIN))
        return max(SPEED_MIN, min(SPEED_MAX, speed))

    def set_speed(self, speed):
        self.speed_multiplier = max(SPEED_MIN, min(SPEED_MAX, int(speed)))
        self.slider_knob_x = self.speed_to_slider_x(self.speed_multiplier)

    def set_speed_from_slider_x(self, slider_x):
        self.set_speed(self.slider_x_to_speed(slider_x))

    def handle_slider_mouse_down(self, position):
        knob_center = (self.slider_knob_x, self.slider_track_rect.centery)
        dx = position[0] - knob_center[0]
        dy = position[1] - knob_center[1]
        on_knob = (dx * dx + dy * dy) <= (self.slider_knob_radius + 3) ** 2
        on_track = self.slider_track_rect.inflate(0, 16).collidepoint(position)

        if on_knob or on_track:
            self.slider_dragging = True
            self.set_speed_from_slider_x(position[0])

    def handle_slider_mouse_up(self):
        self.slider_dragging = False

    def handle_slider_mouse_motion(self, position):
        if self.slider_dragging:
            self.set_speed_from_slider_x(position[0])

    def is_inside_board(self, cell):
        x, y = cell
        return PLAY_LEFT <= x < PLAY_RIGHT and PLAY_TOP <= y < PLAY_BOTTOM

    def is_adjacent(self, from_cell, to_cell):
        return abs(from_cell[0] - to_cell[0]) + abs(from_cell[1] - to_cell[1]) == GRID_SIZE

    def get_neighbours(self, cell, snake_body):
        x, y = cell
        candidates = [
            (x, y - GRID_SIZE),
            (x, y + GRID_SIZE),
            (x - GRID_SIZE, y),
            (x + GRID_SIZE, y),
        ]
        blocked = set(snake_body[:-1])
        return [pos for pos in candidates if self.is_inside_board(pos) and pos not in blocked]

    def bfs_path(self, start_cell, end_cell, snake_body):
        if start_cell == end_cell:
            return []

        queue = deque([start_cell])
        parent = {start_cell: None}

        while queue:
            current = queue.popleft()
            if current == end_cell:
                break

            for neighbour in self.get_neighbours(current, snake_body):
                if neighbour in parent:
                    continue
                parent[neighbour] = current
                queue.append(neighbour)

        if end_cell not in parent:
            return None

        path = []
        current = end_cell
        while parent[current] is not None:
            path.insert(0, current)
            current = parent[current]
        return path

    def simulate_path(self, snake_body, path, grow_last_step=False):
        future_body = snake_body.copy()
        for index, step in enumerate(path):
            future_body.insert(0, step)
            is_growth_step = grow_last_step and index == len(path) - 1
            if not is_growth_step:
                future_body.pop()
        return future_body

    def future_can_reach_tail(self, future_body):
        if len(future_body) <= 1:
            return True
        return self.bfs_path(future_body[0], future_body[-1], future_body) is not None

    def reachable_area(self, start_cell, snake_body):
        blocked = set(snake_body[:-1])
        if start_cell in blocked:
            return 0

        queue = deque([start_cell])
        visited = {start_cell}

        while queue:
            x, y = queue.popleft()
            for neighbour in (
                (x, y - GRID_SIZE),
                (x, y + GRID_SIZE),
                (x - GRID_SIZE, y),
                (x + GRID_SIZE, y),
            ):
                if not self.is_inside_board(neighbour):
                    continue
                if neighbour in blocked or neighbour in visited:
                    continue
                visited.add(neighbour)
                queue.append(neighbour)

        return len(visited)

    def choose_last_resort_step(self):
        head = self.snake.head
        neighbours = self.get_neighbours(head, self.snake.body)
        if not neighbours:
            return None

        fruit_pos = self.fruit.position

        def rank(cell):
            future_body = self.simulate_path(self.snake.body, [cell], grow_last_step=False)
            area = self.reachable_area(cell, future_body)
            if fruit_pos is None:
                distance = 0
            else:
                distance = abs(cell[0] - fruit_pos[0]) + abs(cell[1] - fruit_pos[1])
            return (area, -distance)

        return max(neighbours, key=rank)

    def plan_path(self):
        if self.fruit.position is None:
            return []

        head = self.snake.head
        fruit_path = self.bfs_path(head, self.fruit.position, self.snake.body)
        stagnation_limit = len(self.board_cells) * 2
        force_fruit_attempt = self.steps_since_last_fruit >= stagnation_limit

        if fruit_path:
            future_body = self.simulate_path(self.snake.body, fruit_path, grow_last_step=True)
            if self.future_can_reach_tail(future_body) or force_fruit_attempt:
                return fruit_path

        tail_path = self.bfs_path(head, self.snake.tail, self.snake.body)
        if tail_path:
            return [tail_path[0]]

        safe_step = self.choose_last_resort_step()
        return [safe_step] if safe_step is not None else []

    def is_valid_step(self, next_cell):
        if not self.is_inside_board(next_cell):
            return False
        if not self.is_adjacent(self.snake.head, next_cell):
            return False
        return next_cell not in set(self.snake.body[:-1])

    def next_ai_step(self):
        attempts = 0
        while attempts < 2:
            if not self.path_queue:
                self.path_queue = self.plan_path()
                if not self.path_queue:
                    return None

            next_cell = self.path_queue.pop(0)
            if self.is_valid_step(next_cell):
                return next_cell

            self.path_queue = []
            attempts += 1
        return None

    def end_round(self):
        self.highscore = max(self.highscore, self.snake.score)
        self.game_running = False
        self.path_queue = []
        self.round_end_time = pygame.time.get_ticks()

    def restart_round(self):
        self.snake.reset()
        self.fruit.respawn(set(self.snake.body), self.board_cells)
        self.path_queue = []
        self.game_running = True
        self.steps_since_last_fruit = 0
        self.last_move_time = pygame.time.get_ticks()

    def step_ai(self):
        next_cell = self.next_ai_step()
        if next_cell is None:
            self.end_round()
            return

        x, y = self.snake.head
        direction = (next_cell[0] - x, next_cell[1] - y)
        will_grow = next_cell == self.fruit.position

        self.snake.move(direction, grow=will_grow)
        self.steps_since_last_fruit += 1

        if not self.is_inside_board(self.snake.head) or self.snake.collides_self():
            self.end_round()
            return

        if will_grow:
            self.steps_since_last_fruit = 0
            self.fruit.respawn(set(self.snake.body), self.board_cells)
            self.path_queue = []
            if self.fruit.position is None:
                self.end_round()

    def update(self):
        now = pygame.time.get_ticks()
        if self.game_running:
            move_interval = self.current_move_interval()
            while now - self.last_move_time >= move_interval:
                self.last_move_time += move_interval
                self.step_ai()
                if not self.game_running:
                    break
        elif now - self.round_end_time >= RESTART_DELAY_MS:
            self.restart_round()

    def draw_speed_slider(self):
        speed_label = self.small_font.render(
            f"Speed: {self.speed_multiplier}x", True, SCORE_COLOR
        )
        self.screen.blit(speed_label, (PLAY_LEFT, 16))

        track_y = self.slider_track_rect.centery
        pygame.draw.line(
            self.screen,
            SLIDER_TRACK_BG_COLOR,
            (self.slider_track_rect.left, track_y),
            (self.slider_track_rect.right, track_y),
            self.slider_track_rect.height,
        )
        pygame.draw.line(
            self.screen,
            SLIDER_TRACK_FILL_COLOR,
            (self.slider_track_rect.left, track_y),
            (self.slider_knob_x, track_y),
            self.slider_track_rect.height,
        )

        knob_color = SLIDER_KNOB_DRAG_COLOR if self.slider_dragging else SLIDER_KNOB_COLOR
        pygame.draw.circle(
            self.screen,
            knob_color,
            (self.slider_knob_x, track_y),
            self.slider_knob_radius,
        )

    def draw(self):
        self.screen.fill(BG_COLOR)
        for x in range(PLAY_LEFT, PLAY_RIGHT + GRID_SIZE, GRID_SIZE):
            pygame.draw.line(self.screen, GRID_COLOR, (x, PLAY_TOP), (x, PLAY_BOTTOM))
        for y in range(PLAY_TOP, PLAY_BOTTOM + GRID_SIZE, GRID_SIZE):
            pygame.draw.line(self.screen, GRID_COLOR, (PLAY_LEFT, y), (PLAY_RIGHT, y))

        self.snake.draw(self.screen)
        self.fruit.draw(self.screen)
        self.draw_speed_slider()

        score_text = self.font.render(f"Score: {self.snake.score}", True, SCORE_COLOR)
        highscore_text = self.font.render(f"Highscore: {self.highscore}", True, HIGHSCORE_COLOR)
        self.screen.blit(score_text, (360, 40))
        self.screen.blit(highscore_text, (460, 40))

        if not self.game_running:
            message = self.big_font.render("Round over. Restarting...", True, MESSAGE_COLOR)
            self.screen.blit(message, (145, 70))

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    self.handle_slider_mouse_down(event.pos)
                elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                    self.handle_slider_mouse_up()
                elif event.type == pygame.MOUSEMOTION:
                    self.handle_slider_mouse_motion(event.pos)

            self.update()
            self.draw()
            pygame.display.flip()
            self.clock.tick(FPS)


game = Game()
game.run()
pygame.quit()
