import time
from math import sqrt, atan2, degrees

sx = 0
sy = 0

ex = 0
ey = 0

def move(dx, dy):
    global ex
    global ey
    ex += int(dx)
    ey += int(dy)

def pythag():
    global a
    global b
    a = ex - sx
    b = ey - sy
    c = sqrt(a**2 + b**2)
    return c

def pythag_coords(hypotenuse):
    global x_cord
    global y_cord
    range_hypo = 0
    int_hypo = int(hypotenuse)
    segment_angles = []
    print(f"\nStarting segment: {sx}x, {sy}y")
    for _ in range(int_hypo):
        range_hypo += 1
        time.sleep(1/range_hypo)
        t = range_hypo / hypotenuse
        x_cord = round(sx + t * a, 2)
        y_cord = round(sy + t * b, 2)
        rotation_degrees = round(calculate_rotation(a * t, b * t), 2)
        segment_angles.append(rotation_degrees)
        cords = f"Segment {range_hypo}: {x_cord}x, {y_cord}y, {rotation_degrees}d"
        print(cords)
    print(f"Ending segment: {ex}x, {ey}y\n")

def calculate_rotation(delta_a, delta_b):
    angle_rad = atan2(delta_a, delta_b)
    angle_deg = degrees(angle_rad)
    angle_relative_north = (angle_deg + 360) % 360
    return angle_relative_north

print("Starting X: ", sx)
print("Starting Y: ", sy, "\n")

while True:
    move(input("∆x: "), input("∆y: "))
    hypotenuse = pythag()
    pythag_coords(hypotenuse)
    sx = ex
    sy = ey
