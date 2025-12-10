import tkinter as tk
from tkinter import colorchooser
import random
from shapes import Circle, Rectangle, Square


def random_color():
    return "#{:02x}{:02x}{:02x}".format(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))


class ShapeApp:
    def __init__(self, root):
        self.root = root
        root.title("Shapes Drawer - OOP Demo")

        self.canvas_w = 800
        self.canvas_h = 600
        self.shapes = []

        # Default colors / modes
        self.outline_color = "#000000"
        self.fill_color = "#ff0000"
        self.fill_mode = tk.StringVar(value="random")  # "random", "single", "none"
        self.random_outline = tk.BooleanVar(value=True)

        # Which shape types to include
        self.shape_circle = tk.BooleanVar(value=True)
        self.shape_rectangle = tk.BooleanVar(value=True)
        self.shape_square = tk.BooleanVar(value=True)

        self._build_ui()

    def _build_ui(self):
        frm = tk.Frame(self.root)
        frm.pack(fill=tk.BOTH, expand=True)

        left = tk.Frame(frm, padx=8, pady=8)
        left.pack(side=tk.LEFT, fill=tk.Y)

        right = tk.Frame(frm)
        right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # Controls
        tk.Label(left, text="Number of shapes:").pack(anchor=tk.W)
        self.count_spin = tk.Spinbox(left, from_=1, to=500, width=6)
        self.count_spin.delete(0, tk.END)
        self.count_spin.insert(0, "30")
        self.count_spin.pack(anchor=tk.W, pady=(0, 6))

        tk.Label(left, text="Shape types:").pack(anchor=tk.W)
        tk.Checkbutton(left, text="Circle", variable=self.shape_circle).pack(anchor=tk.W)
        tk.Checkbutton(left, text="Rectangle", variable=self.shape_rectangle).pack(anchor=tk.W)
        tk.Checkbutton(left, text="Square", variable=self.shape_square).pack(anchor=tk.W)

        tk.Label(left, text="Outline:").pack(anchor=tk.W, pady=(8, 0))
        tk.Checkbutton(left, text="Random outline color", variable=self.random_outline).pack(anchor=tk.W)
        out_btn = tk.Button(left, text="Pick outline color", command=self.pick_outline_color)
        out_btn.pack(anchor=tk.W, pady=(4, 6))

        tk.Label(left, text="Fill mode:").pack(anchor=tk.W)
        tk.Radiobutton(left, text="Random colors", variable=self.fill_mode, value="random").pack(anchor=tk.W)
        tk.Radiobutton(left, text="Single color", variable=self.fill_mode, value="single").pack(anchor=tk.W)
        tk.Radiobutton(left, text="No fill", variable=self.fill_mode, value="none").pack(anchor=tk.W)
        fill_btn = tk.Button(left, text="Pick fill color", command=self.pick_fill_color)
        fill_btn.pack(anchor=tk.W, pady=(4, 6))

        tk.Button(left, text="Generate", width=12, command=self.generate_shapes).pack(pady=(6, 4))
        tk.Button(left, text="Clear", width=12, command=self.clear).pack(pady=(0, 4))
        tk.Button(left, text="Quit", width=12, command=self.root.quit).pack(pady=(0, 4))

        self.status_label = tk.Label(left, text="Shapes: 0")
        self.status_label.pack(anchor=tk.W, pady=(8, 0))

        # Canvas
        self.canvas = tk.Canvas(right, width=self.canvas_w, height=self.canvas_h, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True)

    def pick_outline_color(self):
        c = colorchooser.askcolor(color=self.outline_color, title="Choose outline color")
        if c and c[1]:
            self.outline_color = c[1]
            self.random_outline.set(False)

    def pick_fill_color(self):
        c = colorchooser.askcolor(color=self.fill_color, title="Choose fill color")
        if c and c[1]:
            self.fill_color = c[1]

    def generate_shapes(self):
        try:
            n = int(self.count_spin.get())
        except Exception:
            n = 20

        types = []
        if self.shape_circle.get():
            types.append('circle')
        if self.shape_rectangle.get():
            types.append('rectangle')
        if self.shape_square.get():
            types.append('square')

        if not types:
            tk.messagebox.showinfo("No types", "Please select at least one shape type.")
            return

        self.shapes = []
        for i in range(n):
            t = random.choice(types)

            # outline
            if self.random_outline.get():
                outline = random_color()
            else:
                outline = self.outline_color

            # fill
            if self.fill_mode.get() == 'random':
                fill = random_color()
            elif self.fill_mode.get() == 'single':
                fill = self.fill_color
            else:
                fill = ""

            if t == 'circle':
                r = random.randint(8, 80)
                x = random.randint(r, self.canvas_w - r)
                y = random.randint(r, self.canvas_h - r)
                self.shapes.append(Circle(x, y, r, outline, fill, width=random.randint(1, 4)))
            elif t == 'rectangle':
                w = random.randint(20, 200)
                h = random.randint(20, 150)
                x = random.randint(0, max(0, self.canvas_w - w))
                y = random.randint(0, max(0, self.canvas_h - h))
                self.shapes.append(Rectangle(x, y, w, h, outline, fill, width=random.randint(1, 4)))
            else:  # square
                s = random.randint(20, 150)
                x = random.randint(0, max(0, self.canvas_w - s))
                y = random.randint(0, max(0, self.canvas_h - s))
                self.shapes.append(Square(x, y, s, outline, fill, width=random.randint(1, 4)))

        self.draw_all()

    def clear(self):
        self.shapes = []
        self.canvas.delete("all")
        self.status_label.config(text="Shapes: 0")

    def draw_all(self):
        self.canvas.delete("all")
        for fig in self.shapes:
            fig.draw(self.canvas)
        self.status_label.config(text=f"Shapes: {len(self.shapes)}")


if __name__ == '__main__':
    root = tk.Tk()
    app = ShapeApp(root)
    root.mainloop()
