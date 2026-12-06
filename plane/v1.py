import pygame
import sys
import random
import math
from math import sqrt, atan2
import time

pygame.init()

# Window
win_w, win_h = 1200, 800
win = pygame.display.set_mode((win_w, win_h))
pygame.display.set_caption("Pygame Example")

# text
ui_font = pygame.font.SysFont(None, 32)
btn_font = pygame.font.SysFont(None, 26)

# world variables
grav = 0.3
ground_drag = 0.3

# game variables
score = 0
high_score = 0
new_goal = True
goal_pos = (random.uniform(100, win_w - 100), random.uniform(100, win_h - 100))

# Player
pl_size = 5
pl_colour = (0, 128, 255)
pl_x = win_w // 2
pl_y = win_h // 2
pl_pos = (pl_x, pl_y)
pl_thrust = 0.5
pl_drag = 0.1
pl_velocity_x = 0
pl_velocity_y = 0
pl_predict_time = 1
# obverved
pl_obs_prev_x = pl_x
pl_obs_prev_y = pl_y
pl_obs_prev_vx = 0.0
pl_obs_prev_vy = 0.0
pl_est_thrust_x = 0.0
pl_est_thrust_y = 0.0

# Enemy
en_size = 2
en_colour = (255, 0, 0)
en_x = 50
en_y = 750
en_pos = (en_x, en_y)
en_drag = 0.1
en_velocity_x = 0
en_velocity_y = 0
en_velocity = sqrt(en_velocity_x ** 2 + en_velocity_y ** 2)
en_direction = 0

frame_clock = pygame.time.Clock()
fps = 60
is_running = True
debug_enabled = True
debug_button_rect = pygame.Rect(win_w - 150, 12, 138, 34)

class EnemyTrailParticles:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        angle = random.uniform(0, 0.2 * math.pi)
        speed = random.uniform(1, 3)
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed
        self.max_life = random.randint(60, 120)
        self.life = self.max_life

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy -= 0.02  # gravity
        self.vx *= 0.58  # drag
        self.vy *= 0.58
        self.life -= 1
        return self.life > 0

    def draw(self, screen):
        life_ratio = max(0.0, self.life / self.max_life)
        size = max(1, int(4 * life_ratio))
        # Fade from yellow to orange as particles die.
        color = (255, int(200 * life_ratio), 0)
        pygame.draw.circle(screen, color, (int(self.x), int(self.y)), size)

class EnemyCollisionParticles:
    def __init__(self, x, y, cone_center_angle, cone_half_angle_deg, inherited_vx=0.0, inherited_vy=0.0):
        self.x = x
        self.y = y
        cone_half_angle = math.radians(cone_half_angle_deg)
        angle = random.uniform(cone_center_angle - cone_half_angle, cone_center_angle + cone_half_angle)
        speed = random.uniform(8, 18)
        self.vx = math.cos(angle) * speed + inherited_vx * 0.25
        self.vy = math.sin(angle) * speed + inherited_vy * 0.25
        self.max_life = random.randint(25, 55)
        self.life = self.max_life
        self.size = random.uniform(2.0, 4.5)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.2
        self.vx *= 0.96
        self.vy *= 0.96
        self.life -= 1
        return self.life > 0

    def draw(self, screen):
        life_ratio = max(0.0, self.life / self.max_life)
        size = max(1, int(self.size * life_ratio))
        color = (255, int(200 * life_ratio), int(90 * life_ratio))
        pygame.draw.circle(screen, color, (int(self.x), int(self.y)), size)


particles = []
collision_was_active = False


def spawn_collision_shrapnel(
    particle_list,
    x,
    y,
    cone_center_angle,
    cone_half_angle_deg,
    count,
    inherited_vx=0.0,
    inherited_vy=0.0,
):
    for _ in range(count):
        particle_list.append(
            EnemyCollisionParticles(
                x=x,
                y=y,
                cone_center_angle=cone_center_angle,
                cone_half_angle_deg=cone_half_angle_deg,
                inherited_vx=inherited_vx,
                inherited_vy=inherited_vy,
            )
        )



while is_running:

    win.fill((30, 30, 30))

    for evt in pygame.event.get(): # debug button
        if evt.type == pygame.QUIT:
            is_running = False
        if evt.type == pygame.MOUSEBUTTONDOWN and evt.button == 1:
            if debug_button_rect.collidepoint(evt.pos):
                debug_enabled = not debug_enabled

    # player

    key_state = pygame.key.get_pressed()
    if key_state[pygame.K_a]:
        pl_velocity_x -= pl_thrust
    if key_state[pygame.K_d]:
        pl_velocity_x += pl_thrust
    if key_state[pygame.K_w]:
        pl_velocity_y -= pl_thrust
    if key_state[pygame.K_s]:
        pl_velocity_y += pl_thrust

    pl_velocity_y += grav
    pl_velocity_x *= (1 - pl_drag)
    pl_x += pl_velocity_x
    pl_y += pl_velocity_y

    if pl_x < 0:
        pl_x = 0
        if pl_velocity_x < 0:
            pl_velocity_x *= -0.3
    if pl_x > win_w - pl_size:
        pl_x = win_w - pl_size
        if pl_velocity_x > 0:
            pl_velocity_x *= -0.3
    if pl_y < 0:
        pl_y = 0
        if pl_velocity_y < 0:
            pl_velocity_y *= -0.3
    if pl_y > win_h - pl_size:
        pl_y = win_h - pl_size
        if pl_velocity_y > 0:
            pl_velocity_y = 0
        pl_velocity_x *= (1 - ground_drag)

    # observed thrust inference
    pl_obs_vx = pl_x - pl_obs_prev_x
    pl_obs_vy = pl_y - pl_obs_prev_y
    if (1 - pl_drag) != 0:
        pl_est_thrust_x = (pl_obs_vx / (1 - pl_drag)) - pl_obs_prev_vx
    else:
        pl_est_thrust_x = 0.0
    pl_est_thrust_y = pl_obs_vy - pl_obs_prev_vy - grav
    pl_est_thrust_x = max(-pl_thrust, min(pl_thrust, pl_est_thrust_x))
    pl_est_thrust_y = max(-pl_thrust, min(pl_thrust, pl_est_thrust_y))
    pl_obs_prev_x = pl_x
    pl_obs_prev_y = pl_y
    pl_obs_prev_vx = pl_obs_vx
    pl_obs_prev_vy = pl_obs_vy

    pl_predict_x = pl_x
    pl_predict_y = pl_y
    pl_predict_vx = pl_obs_prev_vx
    pl_predict_vy = pl_obs_prev_vy

    pl_predict_x_list = []
    pl_predict_y_list = []

    for _ in range(round(fps * pl_predict_time)):
        pl_predict_vx += pl_est_thrust_x
        pl_predict_vy += pl_est_thrust_y
        pl_predict_vy += grav
        pl_predict_vx *= (1 - pl_drag)
        pl_predict_x += pl_predict_vx
        pl_predict_y += pl_predict_vy

        if pl_predict_x < 0:
            pl_predict_x = 0
            if pl_predict_vx < 0:
                pl_predict_vx *= -0.3
        if pl_predict_x > win_w - pl_size:
            pl_predict_x = win_w - pl_size
            if pl_predict_vx > 0:
                pl_predict_vx *= -0.3
        if pl_predict_y < 0:
            pl_predict_y = 0
            if pl_predict_vy < 0:
                pl_predict_vy *= -0.3
        if pl_predict_y > win_h - pl_size:
            pl_predict_y = win_h - pl_size
            if pl_predict_vy > 0:
                pl_predict_vy = 0
            pl_predict_vx *= (1 - ground_drag)

        pl_predict_x_list.append(pl_predict_x+0.5*pl_size)
        pl_predict_y_list.append(pl_predict_y+0.5*pl_size)

    if debug_enabled:
        pygame.draw.lines(win, (0, 0, 255), False, [(int(pl_predict_x_list[i]), int(pl_predict_y_list[i])) for i in range(len(pl_predict_x_list))], 2)

    pl_center = (pl_x + 0.5 * pl_size, pl_y + 0.5 * pl_size)
    pl_velocity_tip = (pl_center[0] + pl_velocity_x * 30, pl_center[1] + pl_velocity_y * 30)
    pl_predicted_center = (pl_predict_x + 0.5 * pl_size, pl_predict_y + 0.5 * pl_size)

    if debug_enabled:
        pygame.draw.line(win, (255, 0, 0), pl_center, pl_velocity_tip, 5)
        pygame.draw.circle(win, (255, 0, 0), (int(pl_velocity_tip[0]), int(pl_velocity_tip[1])), 5)
    # pygame.draw.line(win, (255, 255, 0), pl_center, pl_predicted_center, 3)
    # pygame.draw.circle(win, (255, 255, 0), (int(pl_predicted_center[0]), int(pl_predicted_center[1])), 5)



    # enemy

    en_thrust = 0.2 * (score/20 + 1)
    en_direction_change_speed = 360 * (score/60 + 1)   # degrees per second

    en_center = (en_x + 0.5 * en_size, en_y + 0.5 * en_size)
    en_speed = sqrt(en_velocity_x ** 2 + en_velocity_y ** 2)
    en_distance = sqrt((pl_center[0] - en_center[0]) ** 2 + (pl_center[1] - en_center[1]) ** 2)
    if pl_predict_x_list:
        missile_speed_for_eta = max(1.0, en_speed)
        frames_to_intercept = int(en_distance / missile_speed_for_eta)
        frames_to_intercept = max(0, min(frames_to_intercept, len(pl_predict_x_list) - 1))
        en_aim_x = pl_predict_x_list[frames_to_intercept]
        en_aim_y = pl_predict_y_list[frames_to_intercept]
    else:
        en_aim_x = pl_center[0]
        en_aim_y = pl_center[1]

    desired_direction = atan2(en_aim_y - en_center[1], en_aim_x - en_center[0])
    max_turn_per_frame = math.radians(en_direction_change_speed) / fps
    angle_error = (desired_direction - en_direction + math.pi) % (2 * math.pi) - math.pi
    angle_error_change = max(-max_turn_per_frame, min(max_turn_per_frame, angle_error))
    en_direction += angle_error_change

    en_velocity_x += math.cos(en_direction) * en_thrust
    en_velocity_y += math.sin(en_direction) * en_thrust
    en_velocity_x *= (1 - en_drag)
    en_velocity_y *= (1 - en_drag)
    en_x += en_velocity_x
    en_y += en_velocity_y

    p = EnemyTrailParticles(en_x + 0.5 * en_size, en_y + 0.5 * en_size)
    p.vx -= en_velocity_x * 0.3
    p.vy -= en_velocity_y * 0.3
    particles.append(p)

    if en_x < 0: # walls
        en_x = 0
        if en_velocity_x < 0:
            en_velocity_x *= -0.3
    if en_x > win_w - en_size:
        en_x = win_w - en_size
        if en_velocity_x > 0:
            en_velocity_x *= -0.3
    if en_y < 0:
        en_y = 0
        if en_velocity_y < 0:
            en_velocity_y *= -0.3
    if en_y > win_h - en_size:
        en_y = win_h - en_size
        if en_velocity_y > 0:
            en_velocity_y *= -0.3

    en_center = (en_x + 0.5 * en_size, en_y + 0.5 * en_size)
    en_velocity_tip = (en_center[0] + en_velocity_x * 30, en_center[1] + en_velocity_y * 30)

    if debug_enabled:
        pygame.draw.line(win, (255, 0, 0), en_center, en_velocity_tip, 2)
        pygame.draw.circle(win, (255, 0, 0), (int(en_velocity_tip[0]), int(en_velocity_tip[1])), 5)
        pygame.draw.circle(win, (255, 255, 0), (int(en_aim_x), int(en_aim_y)), 3)

    en_predict_x = en_x
    en_predict_y = en_y
    en_predict_vx = en_velocity_x
    en_predict_vy = en_velocity_y

    en_predict_x_list = []
    en_predict_y_list = []

    for _ in range(round(fps * pl_predict_time)):
        en_predict_vx += en_velocity_x
        en_predict_vy += en_velocity_y
        en_predict_vy += grav
        en_predict_vx *= (1 - en_drag)
        en_predict_x += en_predict_vx
        en_predict_y += en_predict_vy

        if en_predict_x < 0:
            en_predict_x = 0
            if en_predict_vx < 0:
                en_predict_vx *= -0.3
        if en_predict_x > win_w - en_size:
            en_predict_x = win_w - en_size
            if en_predict_vx > 0:
                en_predict_vx *= -0.3
        if en_predict_y < 0:
            en_predict_y = 0
            if en_predict_vy < 0:
                en_predict_vy *= -0.3
        if en_predict_y > win_h - en_size:
            en_predict_y = win_h - en_size
            if en_predict_vy > 0:
                en_predict_vy = 0
            en_predict_vx *= (1 - ground_drag)

        en_predict_x_list.append(en_predict_x+0.5*en_size)
        en_predict_y_list.append(en_predict_y+0.5*en_size)

    if debug_enabled:
        pygame.draw.lines(win, (255, 255, 0), False, [(int(en_predict_x_list[i]), int(en_predict_y_list[i])) for i in range(len(en_predict_x_list))], 2)

    # game

    # goal

    goal_to_pl_x = pl_center[0] - goal_pos[0]
    goal_to_pl_y = pl_center[1] - goal_pos[1]
    goal_to_pl_dist = sqrt(goal_to_pl_x ** 2 + goal_to_pl_y ** 2)

    if new_goal:
        goal_pos = (random.uniform(100, win_w - 100), random.uniform(100, win_h - 100))
    if goal_to_pl_dist < 25:
        score += 1
        if score > high_score:
            high_score = score
        goal_pos = (random.uniform(100, win_w - 100), random.uniform(100, win_h - 100))
    else:
        new_goal = False

    pygame.draw.circle(win, (0, 255, 0), (int(goal_pos[0]), int(goal_pos[1])), 8)

    # collision

    en_col_range_dis = 30 # pixels infront of enemy
    en_col_range_ang = 10 # degrees cone in front of enemy
    en_col_range = en_col_range_dis * math.cos(math.radians(en_col_range_ang))
    en_col_bound_a = (en_center[0] + en_col_range * math.cos(en_direction - math.radians(en_col_range_ang)), en_center[1] + en_col_range * math.sin(en_direction - math.radians(en_col_range_ang)))
    en_col_bound_b = (en_center[0] + en_col_range * math.cos(en_direction + math.radians(en_col_range_ang)), en_center[1] + en_col_range * math.sin(en_direction + math.radians(en_col_range_ang)))

    if debug_enabled:
        pygame.draw.polygon(win, (255, 0, 255), [en_center, en_col_bound_a, en_col_bound_b], width=1)

    collision_active = False
    to_pl_x = pl_center[0] - en_center[0]
    to_pl_y = pl_center[1] - en_center[1]
    to_pl_dist = sqrt(to_pl_x ** 2 + to_pl_y ** 2)
    if to_pl_dist < en_col_range_dis:
        to_pl_ang = atan2(to_pl_y, to_pl_x)
        ang_diff = (to_pl_ang - en_direction + math.pi) % (2 * math.pi) - math.pi
        if abs(ang_diff) < math.radians(en_col_range_ang):
            collision_active = True
            collision_text = ui_font.render("COLLISION!", True, (255, 0, 255))
            win.blit(collision_text, collision_text.get_rect(center=(win_w // 2, win_h // 2)))

            if not collision_was_active:
                spawn_collision_shrapnel(
                    particle_list=particles,
                    x=pl_center[0],
                    y=pl_center[1],
                    cone_center_angle=to_pl_ang,
                    cone_half_angle_deg=en_col_range_ang,
                    count=65,
                    inherited_vx=pl_velocity_x + en_velocity_x,
                    inherited_vy=pl_velocity_y + en_velocity_y,
                )

    collision_was_active = collision_active

    # particles
    particles = [p for p in particles if p.update()]
    for p in particles:
        p.draw(win)

    # other

    hud_text = ui_font.render(f"Score: {score}", True, (0, 255, 0))
    win.blit(hud_text, hud_text.get_rect(center=(win_w/2, 20)))
    button_colour = (40, 140, 70) if debug_enabled else (120, 60, 60)
    pygame.draw.rect(win, button_colour, debug_button_rect, border_radius=6)
    pygame.draw.rect(win, (220, 220, 220), debug_button_rect, width=2, border_radius=6)
    button_text = btn_font.render(f"Debug: {'ON' if debug_enabled else 'OFF'}", True, (255, 255, 255))
    win.blit(button_text, button_text.get_rect(center=debug_button_rect.center))
    pygame.draw.rect(win, pl_colour, (pl_x, pl_y, pl_size, pl_size))
    pygame.draw.rect(win, en_colour, (en_x, en_y, en_size, en_size))
    pygame.display.flip()
    frame_clock.tick(fps)

pygame.quit()
sys.exit()
