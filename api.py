from math import cos, sin, sqrt, radians, atan2, pi as PI

"""Coordinate-generation API for raster drawing algorithms."""

__all__ = [
    "ligne_bresenhan",
    "ligne_polynomial",
    "symetrie",
    "cercle_bresenhan",
    "cercle_trigonometrique",
    "cercle_polynomial",
    "ellipse_polynomial",
    "ellipse_trigonometrique",
    "ellipse_bresenhan",
    "rotate",
    "update_time",
    "matric_t",
    "transforme",
    "dichotomie_intersection",
    "produit_matrice",
    "translation_3d",
    "transformation_3d",
    "rotation_3d",
    "symetrie_3d",
    "projection_cavaliere",
    "projection_perspective",
]

# =========================================== Ex1 ===========================================
def ligne_bresenhan(start: tuple, end: tuple):
    x, y = start
    dx, dy = end[0] - start[0], end[1] - start[1]
    if dy >= 0 and dx >= dy:
        s = 2 * dy - dx
        i = 0
        points = [start]
        while i <= dx:
            x += 1
            if s >= 0:
                y += 1
                s += 2 * (dy - dx)
            else:
                s += 2 * dy
            points.append((x, y))
            i += 1
        return points

def ligne_polynomial(start: tuple, end: tuple):
    xd, yd = start
    xf, yf = end
    
    dx = xf - xd
    dy = yf - yd
    
    if dx == 0:
        return [(xd, y) for y in range(min(yd, yf), max(yd, yf) + 1)]
        
    a = dy / dx
    b = yd - a * xd
    
    points = []
    step = 1 if xf > xd else -1
    for x in range(xd, xf + step, step):
        y_theorique = a * x + b
        y_pixel = round(y_theorique) 
        points.append((x, y_pixel))
        
    return points


# =========================================== Ex2 ===========================================
def symetrie(coord: tuple, centre: tuple)->list[tuple]:
    x ,y = coord
    h, k = centre
    result = []
    result.append((x + h, y + k))
    result.append((-x + h, y + k))
    result.append((x + h, -y + k))
    result.append((-x + h, -y + k))
    result.append((y + h, x + k))
    result.append((-y + h, x + k))
    result.append((y + h, -x + k))
    result.append((-y + h, -x + k))
    return result

def cercle_bresenhan(centre: tuple, rayon: int, time=-1) -> list[tuple]:
    x, y = 0, rayon
    s = 3 - 2 * rayon
    result = symetrie((x, y), centre)
    while x < y:
        if s < 0:
            s += 4 * x + 6
            x += 1
        else:
            s += 4 * (x - y) + 10
            x += 1
            y -= 1
        result.extend(symetrie((x, y), centre))
    return result


def cercle_trigonometrique(centre: tuple, rayon: int) -> list[tuple]:
    a = 0
    result = []
    while a <= PI/4:
        x = round(rayon * cos(a))
        y = round(rayon * sin(a))
        result.extend(symetrie((x, y), centre))
        a += PI / 1440
    return result

def cercle_polynomial(centre: tuple, rayon: float, pas: float = 0.25, time=-1) -> list[tuple]:
    x = 0
    result = []
    while x <= rayon / sqrt(2):
        y = sqrt(rayon * rayon - x * x)
        result.extend(symetrie((x, y), centre))
        x += pas
    return result

# =========================================== Ex3 ===========================================
def ellipse_polynomial(centre: tuple, a:int, b:int, pas: float = 0.01)->list[tuple]:
    h, k = centre
    x = 0
    result = []
    while x <= a:
        y = k + b * sqrt(1 - (x*x)/(a*a))
        result.append((x+h, y+k))
        result.append((-x+h, y+k))
        result.append((-x+h, -y+k))
        result.append((x+h, -y+k))
        x += pas
    return result

def ellipse_trigonometrique(centre: tuple, a:int, b:int, pas: float = 0.01)->list[tuple]:
    h, k = centre
    result = []
    t = 0
    while t <= 2*PI:
        x = a * cos(t)
        y = b * sin(t)
        result.append((x+h, y+k))
        result.append((-x+h, y+k))
        result.append((-x+h, -y+k))
        result.append((x+h, -y+k))
        t += pas       

    return result

def ellipse_bresenhan(centre: tuple, a:int, b:int)->list[tuple]:
    h, k = centre
    x, y = 0, b
    dx, dy =2* b**2 * x, 2* a**2 * y
    result = []
    p1 = b*b - a*a*b + 0.25*a*a
    while dx < dy:
        result.append((x+h, y+k))
        result.append((-x+h, y+k))
        result.append((-x+h, -y+k))
        result.append((x+h, -y+k))
        if p1 < 0:
            x += 1
            dx = 2 * b * b * x
            p1 += dx + b * b
        else:
            x += 1
            y -= 1
            dx = 2 * b * b * x
            dy = 2 * a * a * y
            p1 += dx - dy + b * b
    p2 = b * b * (x + 0.5) * (x + 0.5) + a * a * (y - 1) * (y - 1) - a * a * b * b
    while y >= 0:
        result.append((x+h, y+k))
        result.append((-x+h, y+k))
        result.append((-x+h, -y+k))
        result.append((x+h, -y+k))
        if p2 > 0:
            y -= 1
            dy = 2 * a * a * y
            p2 += a * a - dy
        else:
            y -= 1
            x += 1
            dx = 2 * b * b * x
            dy = 2 * a * a * y
            p2 += dx - dy + a * a
    return result

# =========================================== Montre ===========================================

def rotate(points, centre, angle):
    cx, cy = centre
    theta = radians(angle)

    result = []

    for x, y in points:
        dx = x - cx
        dy = y - cy

        nx = cx + dx*cos(theta) - dy*sin(theta)
        ny = cy + dx*sin(theta) + dy*cos(theta)

        result.append((round(nx), round(ny)))

    return result

def update_time(h, m, s):
    s += 1 
    m += s//60
    s %= 60
    h += m//60
    m %= 60
    h %= 12
    return h, m, s

# Transformation
def matric_t(window:tuple[tuple], view:tuple[tuple])->tuple:
    Wxl, Wyb = window[0]
    Wxr, Wyt = window[1]
    Vxl, Vyb = view[0]
    Vxr, Vyt = view[1] 
    a = (Vxr - Vxl) / (Wxr - Wxl + 1e-10)
    b = Vxl- a * Wxl
    c = (Vyt - Vyb) / (Wyt - Wyb + 1e-10)
    d = Vyb - c * Wyb
    return [
        [a, 0, 0],
        [0, c, 0],
        [b, d, 1]
    ]

def produit_matrice(A: list[list], B: list[list]) -> list[list]:
    if not A or not B:
        raise ValueError("Les matrices doivent contenir au moins une ligne.")

    colonnes_a = len(A[0])
    colonnes_b = len(B[0])
    if any(len(ligne) != colonnes_a for ligne in A):
        raise ValueError("La première matrice doit être rectangulaire.")
    if any(len(ligne) != colonnes_b for ligne in B):
        raise ValueError("La deuxième matrice doit être rectangulaire.")
    if colonnes_a != len(B):
        raise ValueError("Les dimensions des matrices ne permettent pas leur multiplication.")

    return [
        [
            sum(A[i][k] * B[k][j] for k in range(colonnes_a))
            for j in range(colonnes_b)
        ]
        for i in range(len(A))
    ]


def transforme(points: list[tuple], matric: list[list]) -> list[tuple]:
    result = []
    for p in points:
        p_h = list(p) + [1]
        transformed = produit_matrice([p_h], matric)[0]
        result.append(transformed[:-1])
    return result

def dichotomie_intersection(seg1, seg2, eps=1e-6, max_iter=100):
    A, B = seg1
    C, D = seg2

    def f(P):
        return ((B[0]-A[0])*(P[1]-A[1])
              - (B[1]-A[1])*(P[0]-A[0]))

    fC, fD = f(C), f(D)

    if fC * fD > 0:
        return None

    left, right = 0.0, 1.0

    for _ in range(max_iter):
        mid = (left + right) / 2

        P = (
            C[0] + mid * (D[0]-C[0]),
            C[1] + mid * (D[1]-C[1])
        )

        fm = f(P)

        if abs(fm) < eps or right-left < eps:
            t = ((P[0]-A[0])*(B[0]-A[0])
               + (P[1]-A[1])*(B[1]-A[1])) / (
                   (B[0]-A[0])**2 + (B[1]-A[1])**2
               )

            if 0 <= t <= 1:
                return P

            return None

        if fC * fm < 0:
            right = mid
        else:
            left = mid

    return None



def point_dans_polygone(point, polygone, eps=1e-9):
    px, py = point
    somme = 0

    n = len(polygone)

    for i in range(n):
        x1, y1 = polygone[i]
        x2, y2 = polygone[(i + 1) % n]

        # Vecteurs allant de P vers les deux sommets
        ax, ay = x1 - px, y1 - py
        bx, by = x2 - px, y2 - py

        # Vérifier si P est sur le segment
        cross = ax * by - ay * bx
        dot = ax * bx + ay * by

        if abs(cross) < eps and dot <= eps:
            return True

        # Angle signé entre les deux vecteurs
        angle = atan2(cross, dot)

        somme += angle

    return abs(somme) > PI


# ====================== Infographie 3D

def translation_3d(points: list[tuple], translation_vector: tuple) -> list[tuple]:
    return produit_matrice(points, [
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [translation_vector[0], translation_vector[1], translation_vector[2], 1]
    ])

def transformation_3d(points: list[tuple], transformation_matrix: list[list]) -> list[tuple]:
    return produit_matrice(points, transformation_matrix)

def rotation_3d(points: list[tuple], axis: str, angle: float) -> list[tuple]:
    theta = radians(angle)
    if axis == 'x':
        rotation_matrix = [
            [1, 0, 0, 0],
            [0, cos(theta), -sin(theta), 0],
            [0, sin(theta), cos(theta), 0],
            [0, 0, 0, 1]
        ]
    elif axis == 'y':
        rotation_matrix = [
            [cos(theta), 0, sin(theta), 0],
            [0, 1, 0, 0],
            [-sin(theta), 0, cos(theta), 0],
            [0, 0, 0, 1]
        ]
    elif axis == 'z':
        rotation_matrix = [
            [cos(theta), -sin(theta), 0, 0],
            [sin(theta), cos(theta), 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1]
        ]
    else:
        raise ValueError("Axis must be 'x', 'y', or 'z'.")

    return transformation_3d(points, rotation_matrix)

def symetrie_3d(points: list[tuple], plane: str) -> list[tuple]:
    if plane == 'xy':
        symmetry_matrix = [
            [1, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, -1, 0],
            [0, 0, 0, 1]
        ]
    elif plane == 'xz':
        symmetry_matrix = [
            [1, 0, 0, 0],
            [0, -1, 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1]
        ]
    elif plane == 'yz':
        symmetry_matrix = [
            [-1, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1]
        ]
    else:
        raise ValueError("Plane must be 'xy', 'xz', or 'yz'.")

    return transformation_3d(points, symmetry_matrix)



def projection_cavaliere(points: list[tuple], angle=45, k=0.5):
    theta = radians(angle)

    M = [
        [1, 0, 0],
        [0, 1, 0],
        [k * cos(theta), k * sin(theta), 0],
        [0, 0, 1]
    ]

    return transforme(points, M)

def projection_perspective(points: list[tuple], d: float = 1) -> list[tuple]:
    if d == 0:
        raise ValueError("La distance de projection d doit être non nulle.")

    M = [
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 0, -1 / d],
        [0, 0, 0, 1]
    ]

    points_homogenes = []
    for point in points:
        if len(point) == 3:
            points_homogenes.append([*point, 1])
        elif len(point) == 4:
            points_homogenes.append(list(point))
        else:
            raise ValueError("Chaque point doit avoir 3 coordonnées, ou 4 en coordonnées homogènes.")

    points_transformes = produit_matrice(points_homogenes, M)
    points_projetes = []
    for x, y, _, w in points_transformes:
        if abs(w) < 1e-12:
            raise ValueError("Un point se trouve sur le plan de projection.")
        points_projetes.append((x / w, y / w))

    return points_projetes

if __name__ == "__main__":
    # Test de la fonction projection_cavaliere
    points_3d = [
        (0, 0, 0 ,1),
        (0, 0, 1, 1),
        (1, 0, 1, 1),
        (1, 0, 0, 1),
        (0, 1, 0, 1),
        (0, 1, 1, 1),
        (1, 1, 1, 1),
        (1, 1, 0, 1)
    ]

    print(produit_matrice(points_3d, [
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 0, -0.1],
        [0, 0, 0, 1]
    ]))