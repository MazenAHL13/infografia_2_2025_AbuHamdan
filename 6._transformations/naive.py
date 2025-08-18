import arcade
import math
import numpy as np

WIDTH = 1280
HEIGHT = 720
TITLE = "hola arcade"

points = [
    (100, 100),
    (300, 100),
    (300, 300),
    (100, 300)
]

# ---------- Utilidades de matrices homogéneas (3x3) ----------
def T(tx: float, ty: float) -> np.ndarray:
    return np.array([
        [1.0, 0.0, tx],
        [0.0, 1.0, ty],
        [0.0, 0.0, 1.0],
    ], dtype=float)

def S(sx: float, sy: float) -> np.ndarray:
    return np.array([
        [sx,  0.0, 0.0],
        [0.0, sy,  0.0],
        [0.0, 0.0, 1.0],
    ], dtype=float)

def R(deg: float) -> np.ndarray:
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return np.array([
        [ c, -s, 0.0],
        [ s,  c, 0.0],
        [0.0, 0.0, 1.0],
    ], dtype=float)

# ---------------------------- Poly ----------------------------
class Poly:
    def __init__(self, vertices, color=arcade.color.RED):
        self.vertices = np.array(vertices, dtype=float)  # shape (N, 2)
        self.color = color

    def _centroid(self):
        # Centroide simple (promedio de vértices)
        return self.vertices.mean(axis=0)  # (cx, cy)

    def _apply_matrix(self, M: np.ndarray):
        """Aplica M(3x3) a todos los vértices (N,2) en coordenadas homogéneas."""
        n = self.vertices.shape[0]
        ones = np.ones((n, 1), dtype=float)
        Vh = np.hstack([self.vertices, ones])        # (N,3)
        # Usamos vectores columna: p' = M @ p  => trabajamos transponiendo
        Vp = (M @ Vh.T).T                            # (N,3)
        # Afín: w = 1; normalizamos por si acaso
        w = Vp[:, 2:3]
        w[w == 0] = 1.0
        self.vertices = Vp[:, :2] / w

    def draw(self):
        arcade.draw_polygon_outline(self.vertices.tolist(), self.color, 3)

    def translate(self, dx: float, dy: float):
        self._apply_matrix(T(dx, dy))

    def scale(self, s: float = None, *, sx: float = None, sy: float = None, pivot=None):
        """
        Escala uniforme con 's' o no-uniforme con (sx, sy).
        - pivot=None → centroide; pivot=(px,py) para pivote arbitrario.
        """
        if s is not None:
            sx = sy = float(s)
        else:
            if sx is None or sy is None:
                raise ValueError("Provee 's' o ambos 'sx' y 'sy'.")

        if pivot is None:
            px, py = self._centroid()
        else:
            px, py = pivot

        M = T(px, py) @ S(sx, sy) @ T(-px, -py)
        self._apply_matrix(M)

    def rotate(self, angle_deg: float, pivot=None):
        """
        Rota 'angle_deg' grados.
        - pivot=None → centroide; pivot=(px,py) para pivote arbitrario.
        """
        if pivot is None:
            px, py = self._centroid()
        else:
            px, py = pivot

        M = T(px, py) @ R(angle_deg) @ T(-px, -py)
        self._apply_matrix(M)


class TransformView(arcade.View):
    def __init__(self):
        super().__init__()
        self.background_color = arcade.color.BLACK
        self.poly = Poly(points)                                   # rojo
        self.poly2 = Poly(points, arcade.color.GREEN)              # verde
        self.poly2.rotate(45)   
        self.poly2.translate(511,301)                                   # rota sobre su centro
        self.poly2.scale(2)                                      # escala sobre su centro

    def on_draw(self):
        self.clear()
        self.poly.draw()
        self.poly2.draw()

def main():
    window = arcade.Window(WIDTH, HEIGHT, TITLE)
    game = TransformView()
    window.show_view(game)
    arcade.run()

if __name__ == "__main__":
    main()