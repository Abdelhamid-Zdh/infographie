from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QWidget


class DrawingWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Infographie TP")
        self.pixels = []

    def draw_pixel(self, x, y, color):
        self.pixels.append((x, y, QColor(color)))

    def paintEvent(self, event):
        painter = QPainter(self)

        for x, y, color in self.pixels:
            painter.setPen(color)
            painter.drawPoint(x, y)

    def draw(self, points: list, color="white"):
        for x, y in points:
            self.draw_pixel(x, y, color)

        self.update()

    def clear(self):
        self.pixels.clear()
        self.update()

    def clear_pixels(self, points: list):
        points = set(points)
        self.pixels = [
            p for p in self.pixels
            if (p[0], p[1]) not in points
        ]
        self.update()

    def clear_and_draw(self, points: list, color="white"):
        self.pixels.clear()
        self.draw(points, color)