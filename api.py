from math import cos, degrees, sin, sqrt, radians, atan2, pi as PI
_all_ = ["ligne_bresenhan", "ligne_polynomial", "cercle_bresenhan", "cercle_trigonometrique", "cercle_polynomial", "ellipse_polynomial", "ellipse_trigonometrique", "ellipse_bresenhan", "symetrie", "aretes", "produit_deux_matrice", "produit_matricielle", "translation_3d", "rotation_3d", "symetrie_3d", "projection_parallele", "projection_cavaliere", "projection_cabinet", "projection_perspective"]

# Chapitre 1: Géométrie 2D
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

def ligne_polynomial(start, end):
    xd, yd = (round(coordinate) for coordinate in start)
    xf, yf = (round(coordinate) for coordinate in end)
    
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

# Chapitre 2: Fenetrage
def fenetrage(window:tuple[tuple], view:tuple[tuple])->tuple:
    Wxl, Wyb = window[0]
    Wxr, Wyt = window[1]
    Vxl, Vyb = view[0]
    Vxr, Vyt = view[1] 
    a = (Vxr - Vxl) / (Wxr - Wxl + 1e-10)
    b = Vxl- a * Wxl
    c = (Vyt - Vyb) / (Wyt - Wyb + 1e-10)
    d = Vyb - c * Wyb
    return [[a, 0, 0],[0, c, 0],[b, d, 1]]


def point_sur_segment(P: tuple, A: tuple, B: tuple) -> bool:
    px, py = P
    ax, ay = A
    bx, by = B

    produit = (px - ax) * (by - ay) - (py - ay) * (bx - ax)

    if abs(produit) > 1e-10:
        return False

    return (
        min(ax, bx) - 1e-10 <= px <= max(ax, bx) + 1e-10
        and
        min(ay, by) - 1e-10 <= py <= max(ay, by) + 1e-10
    )


def point_dans_polygone(P: tuple, polygone: list[tuple]) -> bool:
    somme = 0
    n = len(polygone)

    for i in range(n):
        A = polygone[i]
        B = polygone[(i + 1) % n]

        # Le point appartient au contour
        if point_sur_segment(P, A, B):
            return True

        # Vecteurs allant du point testé vers les sommets
        ux = A[0] - P[0]
        uy = A[1] - P[1]

        vx = B[0] - P[0]
        vy = B[1] - P[1]

        # Produit vectoriel et produit scalaire
        determinant = ux * vy - uy * vx
        produit = ux * vx + uy * vy

        somme += atan2(determinant, produit)

    return abs(abs(somme) - 2 * PI) < 1e-8


# Chapitre 3: Geometrie 3D

def produit_deux_matrice(A: list[list[float]], B: list[list[float]]) -> list[list[float]]:
    result = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]
    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                result[i][j] += A[i][k] * B[k][j]
    return result

def produit_matricielle(*A: list[list[float]]) -> list[list[float]]:
    result = A[0]
    for i in range(1, len(A)):
        result = produit_deux_matrice(result, A[i])
    return result

def aretes(X: list[list[float]], a: list[tuple[int, int]]) -> list[tuple[int, int]]:
    result = []
    for e1, e2 in a:
        result.extend(ligne_polynomial(X[e1], X[e2]))
    return result

def tronsformation_3d(X:list[list[float]], matrice_transformation:list[list[float]]):
    X_homogene = [[round(x[0], 2), round(x[1], 2), round(x[2], 2), 1] for x in X]
    return [A[:3] for A in produit_deux_matrice(X_homogene, matrice_transformation)]
    

def translation_3d(X: list[list[float]], vecteur_translation: list[float]) -> list[list[float]]:
    T = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [vecteur_translation[0], vecteur_translation[1], vecteur_translation[2], 1]]
    return tronsformation_3d(X, T)

def rotation_3d(X: list[list[float]], angle: float, axe: str) -> list[list[float]]:
    rad = radians(angle)
    match axe:
        case 'x':
            R = [[1, 0, 0, 0], [0, cos(rad), sin(rad), 0], [0, -sin(rad), cos(rad), 0], [0, 0, 0, 1]]
        case 'y':
            R = [[cos(rad), 0, -sin(rad), 0], [0, 1, 0, 0], [sin(rad), 0, cos(rad), 0], [0, 0, 0, 1]]
        case 'z':
            R = [[cos(rad), sin(rad), 0, 0], [-sin(rad), cos(rad), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    return tronsformation_3d(X, R)

def symetrie_3d(X: list[list[float]], axe: str) -> list[list[float]]:
    match axe:
        case 'xy':
            S = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, -1, 0], [0, 0, 0, 1]]
        case 'yz':
            S = [[-1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
        case 'xz':
            S = [[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    return tronsformation_3d(X, S)

def projection_parallele(X: list[list[float]], angle: float, facteur: float) -> list[list[float]]:
    M = [[1, 0, 0, 0], [0, 1, 0, 0], [facteur * cos(radians(angle)), facteur * sin(radians(angle)), 1, 0], [0, 0, 0, 1]]
    return tronsformation_3d(X, M)

def projection_cavaliere(X: list[list[float]], angle: float = 45, facteur: float = 1) -> list[list[float]]:
    return projection_parallele(X, angle=angle, facteur=facteur)

def projection_cabinet(X: list[list[float]], angle: float = 45, facteur: float = 0.5) -> list[list[float]]:
    return projection_parallele(X, angle=angle, facteur=facteur)

def projection_perspective(X: list[list[float]], d: float) -> list[list[float]]:
    P = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, -1/d], [0, 0, 0, 1]]
    X_homogene = [[round(x[0], 2), round(x[1], 2), round(x[2], 2), 1] for x in X]
    result = produit_deux_matrice(X_homogene, P)
    return [[round(A[0]/A[3], 2), round(A[1]/A[3], 2), 0] for A in result]

def rotation_vers_z(vecteur: tuple[int, int, int]) -> list[list[float]]:
    """Retourne la matrice de rotation qui aligne le vecteur avec l'axe Z."""
    a, b, c = vecteur
    B = sqrt(b**2 + c**2)
    A = sqrt(a**2 + b**2 + c**2)
    if A == 0: return None 
    if B == 0: return [[1, 0, 0, 0],[0, 1, 0, 0],[0, 0, 1 if c > 0 else -1, 0],[0, 0, 0, 1]]
    Rx = [[1, 0, 0, 0],[0, c/B, b/B, 0],[0, -b/B, c/B, 0],[0, 0, 0, 1]]
    Ry = [[B/A, 0, a/A, 0],[0, 1, 0, 0],[-a/A, 0, B/A, 0],[0, 0, 0, 1]]

    return produit_matricielle(Rx, Ry)

def projection_perspective_quelconque(point_plan, vecteur, centre_projection):
    n1, n2, n3 = vecteur
    x0, y0, z0 = point_plan
    cx, cy, cz = centre_projection

    d = n1*x0 + n2*y0 + n3*z0
    h = d - (n1*cx + n2*cy + n3*cz)

    M = [[1, 0, 0, n1/h],[0, 1, 0, n2/h],[0, 0, 1, n3/h],[0, 0, 0, 0]]

    def translation(centre):
        return [[1, 0, 0, 0],[0, 1, 0, 0],[0, 0, 1, 0],[centre[0], centre[1], centre[2], 1]]

    return produit_matricielle(translation([-cx, -cy, -cz]),M,translation([cx, cy, cz]))

if __name__ == "__main__":
    cube = [[0,0,0], [1,0,0], [1,1,0], [0,1,0], [0,0,1], [1,0,1], [1,1,1], [0,1,1]]
    pt_plan = (0, 0, 1)
    centre_projection = (20,1,0)
    vecteur = (1, 0, 1)

    matrice_projection = projection_perspective_quelconque(pt_plan, vecteur, centre_projection)
    print(matrice_projection)