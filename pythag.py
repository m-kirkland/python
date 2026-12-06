
from math import sqrt

start_x = 14
start_y = 304

end_x = -200
end_y = 12


def pythag(sx, sy, ex, ey):
    global a
    global b
    a = ex - sx
    b = ey - sy
    c = sqrt(a**2 + b**2)
    return c

def pythag_cords(hypotenuse):
    range_hypo = 0
    int_hypo = int(hypotenuse)
    for int_hypo in range(int_hypo):
        range_hypo += 1 
        t = range_hypo / hypotenuse
        x = round(start_x + t*a, 2)
        y = round(start_y + t*b, 2)
        cords = f"CO-ORDS at segment {range_hypo}: {x}, {y}"
        print(cords)

print("Starting X: ", start_x)
print("Starting Y: ", start_y, '\n')

print("End X: ", end_x)
print("End Y: ", end_y, '\n')

print("Shortest distance: ", pythag(start_x, start_y, end_x, end_y), '\n')

pythag_cords(pythag(start_x, start_y, end_x, end_y))
