import tkinter as tk
from tkinter import ttk
import vtk
from vtk.util import numpy_support
import numpy as np
import threading
import time

# Starting and ending coordinates
sx, sy, sz = 0, 0, 0
ex, ey, ez = 0, 0, 0

# Global segmented points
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
    c = np.sqrt(a**2 + b**2 + d**2)
    return c

def pythag_coords(hypotenuse):
    global sx, sy, sz, segmented_points
    range_hypo = 0
    int_hypo = int(hypotenuse)
    print(f"\nStarting segment: {sx}, {sy}, {sz}")
    for _ in range(int_hypo):
        range_hypo += 1
        time.sleep(1/range_hypo)
        t = range_hypo / hypotenuse
        x_cord = round(sx + t * (ex - sx), 2)
        y_cord = round(sy + t * (ey - sy), 2)
        z_cord = round(sz + t * (ez - sz), 2)
        segmented_points.append((x_cord, y_cord, z_cord))
        cords = f"Segment {range_hypo}: {x_cord}, {y_cord}, {z_cord}"
        print(cords)
    print(f"Ending segment: {ex}, {ey}, {ez}\n")
    sx, sy, sz = ex, ey, ez  # Update starting coordinates

class LivePlotApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Live 3D Submarine Plot")

        # Create a frame for the VTK widget
        self.vtk_frame = ttk.Frame(self.root)
        self.vtk_frame.pack(fill=tk.BOTH, expand=True)

        # VTK Renderer and RenderWindow
        self.renderer = vtk.vtkRenderer()
        self.renderWindow = vtk.vtkRenderWindow()
        self.renderWindow.AddRenderer(self.renderer)

        # VTK RenderWindowInteractor
        self.interactor = vtk.vtkRenderWindowInteractor()
        self.interactor.SetRenderWindow(self.renderWindow)

        # VTK widget in the Tkinter frame
        self.vtk_widget = self.interactor.GetRenderWindow().GetInteractor()
        self.vtk_widget.Initialize()
        self.vtk_widget.Start()

        self.vtk_widget.SetSize(self.vtk_frame.winfo_width(), self.vtk_frame.winfo_height())
        self.vtk_widget.GetRenderWindow().SetWindowInfo(str(self.vtk_frame.winfo_id()))

        # Load the submarine model
        self.load_submarine_model()

        # Start the update loop
        self.update_loop()

    def load_submarine_model(self):
        reader = vtk.vtkSTLReader()
        reader.SetFileName("submarine.stl")
        reader.Update()

        mapper = vtk.vtkPolyDataMapper()
        mapper.SetInputConnection(reader.GetOutputPort())

        self.actor = vtk.vtkActor()
        self.actor.SetMapper(mapper)

        self.renderer.AddActor(self.actor)
        self.renderer.SetBackground(0.1, 0.2, 0.4)  # Background color

        self.renderWindow.Render()

    def update_loop(self):
        if segmented_points:
            x, y, z = segmented_points.pop(0)
            self.actor.SetPosition(x, y, z)
            self.renderWindow.Render()
        
        # Call this method again after 100ms
        self.root.after(100, self.update_loop)

if __name__ == "__main__":
    root = tk.Tk()
    app = LivePlotApp(root)

    def get_user_input():
        while True:
            dx = input("∆x: ")
            dy = input("∆y: ")
            dz = input("∆z: ")
            move(dx, dy, dz)

    # Run user input in a separate thread to keep the tkinter mainloop running
    input_thread = threading.Thread(target=get_user_input, daemon=True)
    input_thread.start()

    root.mainloop()
