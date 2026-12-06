import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.animation as animation
import random

class LivePlotApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Live X and Y Plot")

        # Create a frame for the plot
        self.plot_frame = ttk.Frame(self.root)
        self.plot_frame.pack(fill=tk.BOTH, expand=True)

        # Create a figure and axis for the plot
        self.figure, self.ax = plt.subplots()
        self.ax.set_title("Location: x, y")
        self.ax.set_xlabel("X")
        self.ax.set_ylabel("Y")

        # Initial data for the plot
        self.x_coords = []
        self.y_coords = []

        # Create a canvas to display the plot in the tkinter window
        self.canvas = FigureCanvasTkAgg(self.figure, master=self.plot_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Start the animation
        self.ani = animation.FuncAnimation(self.figure, self.update_plot, interval=1000)

    def update_plot(self, frame):
        # Generate new data points
        if len(self.x_coords) > 0:
            new_x = self.x_coords[-1] + 1
        else:
            new_x = 0
        new_y = random.randint(0, 10)

        self.x_coords.append(new_x)
        self.y_coords.append(new_y)

        # Clear the previous plot
        self.ax.cla()

        # Plot the new data
        self.ax.plot(self.x_coords, self.y_coords, marker='o')

        # Set plot titles and labels
        self.ax.set_title("Live X and Y Coordinates")
        self.ax.set_xlabel("X")
        self.ax.set_ylabel("Y")

        # Redraw the canvas
        self.canvas.draw()

if __name__ == "__main__":
    root = tk.Tk()
    app = LivePlotApp(root)
    root.mainloop()
