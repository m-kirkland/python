import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.animation as animation
from math import sqrt
import threading
import time

sx, sy, sz = 0, 0, 0
ex, ey, ez = 0, 0, 0

segmented_points = []

def move(dx, dy, dz):
    global ex, ey, ez
    ex += int(dx)
    ey += int(dy)
    ez += int(dz)
    pythag_coords(pythag())

def pythag():
    a = ex - sx
    b = ey - sy
    d = ez - sz
    c = sqrt(a**2 + b**2 + d**2)
    return c

def pythag_coords(hypotenuse):
    global sx, sy, sz, segmented_points
    range_hypo = 0
    int_hypo = int(hypotenuse)
    print(f"\nStarting segment: {sx}x, {sy}y, {sz}z")
    for _ in range(int_hypo):
        range_hypo += 1
        time.sleep(1/range_hypo)
        t = range_hypo / hypotenuse
        x_cord = round(sx + t * (ex - sx), 2)
        y_cord = round(sy + t * (ey - sy), 2)
        z_cord = round(sz + t * (ez - sz), 2)
        segmented_points.append((x_cord, y_cord, z_cord))
        cords = f"Segment {range_hypo}: {x_cord}x, {y_cord}y, {z_cord}z"
        print(cords)
    print(f"Ending segment: {ex}x, {ey}y, {ez}z\n")
    sx, sy, sz = ex, ey, ez  # Update starting coordinates

class LivePlotApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Live X, Y, Z Plot")

        # Create a frame for the plot
        self.plot_frame = ttk.Frame(self.root)
        self.plot_frame.pack(fill=tk.BOTH, expand=True)

        # Create a figure and axis for the plot
        self.figure = plt.figure()
        self.ax = self.figure.add_subplot(111, projection='3d')
        self.ax.set_title("Location: x, y, z")
        self.ax.set_xlabel("X")
        self.ax.set_ylabel("Y")
        self.ax.set_zlabel("Z")

        # Initial data for the plot
        self.x_coords = [sx]
        self.y_coords = [sy]
        self.z_coords = [sz]

        # Create a canvas to display the plot in the tkinter window
        self.canvas = FigureCanvasTkAgg(self.figure, master=self.plot_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Start the animation
        self.ani = animation.FuncAnimation(self.figure, self.update_plot, interval=0)

    def update_plot(self, frame):
        global segmented_points

        # Extract x, y, z coordinates from segmented points
        if segmented_points:
            x_segmented, y_segmented, z_segmented = zip(*segmented_points)
            self.x_coords.extend(x_segmented)
            self.y_coords.extend(y_segmented)
            self.z_coords.extend(z_segmented)
            segmented_points.clear()

        # Clear the previous plot
        self.ax.cla()

        # Plot the new data
        self.ax.plot(self.x_coords, self.y_coords, self.z_coords, marker='o')

        # Set plot titles and labels
        self.ax.set_title("Live X, Y, Z Coordinates")
        self.ax.set_xlabel("X")
        self.ax.set_ylabel("Y")
        self.ax.set_zlabel("Z")

        # Redraw the canvas
        self.canvas.draw()

if __name__ == "__main__":
    root = tk.Tk()
    app = LivePlotApp(root)
    
    def get_user_input():
        while True:
            try:
                dx = int(input("∆x: "))
            except:
                print('Has to be an integer.')
                break
            try:
                dy = int(input("∆y: "))
            except:
                print('Has to be an integer.')
                break
            try:
                dz = int(input("∆z: "))
            except:
                print('Has to be an integer.')
                break
            move(dx, dy, dz)

    # Run user input in a separate thread to keep the tkinter mainloop running
    input_thread = threading.Thread(target=get_user_input, daemon=True)
    input_thread.start()

    root.mainloop()
