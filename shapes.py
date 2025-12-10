from abc import ABC, abstractmethod


class Figure(ABC):
    """Базовый класс для всех фигур."""
    def __init__(self, x, y, outline_color="black", fill_color="", width=2):
        self.x = x
        self.y = y
        self.outline_color = outline_color
        self.fill_color = fill_color
        self.width = width

    @abstractmethod
    def draw(self, canvas):
        """Нарисовать фигуру на переданном `tkinter.Canvas`."""
        raise NotImplementedError


class Circle(Figure):
    def __init__(self, x, y, radius, outline_color="black", fill_color="", width=2):
        super().__init__(x, y, outline_color, fill_color, width)
        self.radius = radius

    def draw(self, canvas):
        x0 = self.x - self.radius
        y0 = self.y - self.radius
        x1 = self.x + self.radius
        y1 = self.y + self.radius
        canvas.create_oval(x0, y0, x1, y1,
                           outline=self.outline_color,
                           fill=self.fill_color or "",
                           width=self.width)


class Rectangle(Figure):
    def __init__(self, x, y, w, h, outline_color="black", fill_color="", width=2):
        super().__init__(x, y, outline_color, fill_color, width)
        self.w = w
        self.h = h

    def draw(self, canvas):
        canvas.create_rectangle(self.x, self.y, self.x + self.w, self.y + self.h,
                                outline=self.outline_color,
                                fill=self.fill_color or "",
                                width=self.width)


class Square(Rectangle):
    def __init__(self, x, y, size, outline_color="black", fill_color="", width=2):
        super().__init__(x, y, size, size, outline_color, fill_color, width)
