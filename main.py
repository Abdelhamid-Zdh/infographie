import os

from api import projection_perspective
os.environ["QT_QPA_PLATFORM"] = "xcb"

import sys
from math import cos, radians, sin, sqrt
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer
from datetime import datetime
from math import cos, sin, radians
import time

from api import *

test_api = "--test-api" in sys.argv
if test_api:
    sys.argv.remove("--test-api")

from renderer import DrawingWindow

app = QApplication(sys.argv)

window = DrawingWindow()
window.show()
h = window.height()
w = window.width()

timer = QTimer()


"""Horloge"""
# def rotate(points, centre, angle):
#     cx, cy = centre
#     theta = radians(angle)
#     result = []
#     for x, y in points:
#         dx = x - cx
#         dy = y - cy
#         nx = cx + dx*cos(theta) - dy*sin(theta)
#         ny = cy + dx*sin(theta) + dy*cos(theta)
#         result.append((round(nx), round(ny)))
#     return result

# centre = (w // 2, h // 2)
# rayon = min(w, h) // 2 - int(min(w, h) * 0.05)
# cadre = cercle_bresenhan(centre, rayon)
# n = ligne_polynomial((w // 2, h // 2 - rayon + 15),(w // 2, h // 2 - rayon + 40))

# aiguille_h = ligne_polynomial(centre,(w // 2, h // 2 - rayon // 3))
# aiguille_m = ligne_polynomial(centre,(w // 2, h // 2 - rayon + 25))
# aiguille_s = ligne_polynomial(centre,(w // 2, h // 2 - rayon + 25))

# def horloge():
#     window.clear()
#     window.draw(cadre, "#F7EAD5")
#     for i in range(12):
#         window.draw(rotate(n, centre, (360 / 12) * i), "#F7EAD5")

#     now = datetime.now()
#     angle_h = ((now.hour % 12) + now.minute / 60 + now.second / 3600) * 30
#     angle_m = (now.minute + now.second / 60) * 6
#     angle_s = now.second * 6

#     window.draw(rotate(aiguille_h, centre, angle_h))
#     window.draw(rotate(aiguille_m, centre, angle_m))
#     window.draw(rotate(aiguille_s, centre, angle_s), "gray")

# timer.timeout.connect(horloge)
# timer.start(1000)
# sys.exit(app.exec())


"""Fenetrage"""
# def fenetre():
#     window.clear()
#     cercle = cercle_bresenhan((min(w, h) // 4, min(w, h) // 4), min(w, h) // 4)
#     matric_fenetrage = fenetrage(((0, 0), (w, h)), ((0, 0), (w * 2, h * 2)))
#     cercle_transforme = []
#     for point in cercle:
#         point_homogene = (point[0], point[1], 1)
#         point_transforme = produit_matricielle([point_homogene], matric_fenetrage)[0]
#         cercle_transforme.append((point_transforme[0], point_transforme[1]))
#     window.draw(cercle_transforme, "white")
# timer.timeout.connect(fenetre)
# timer.start(1000)
# sys.exit(app.exec())



"""Juste une projection d'un cube"""
# def cube():
#     unite = 100
#     P = [[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]]
#     X = projection_perspective(P, .5)
#     connections = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
#     X = [[x[0] * unite, x[1] * unite] for x in X]
#     window.draw(aretes(X, connections))


# timer.timeout.connect(cube)
# timer.start(1000)
# sys.exit(app.exec())


"""Rotation d'un cube autour d'un axe quelconque"""
"""Rotation autour un axe dans le plan xy d'une angle de 30 degres avec Y et intersection avec X dans x = 5"""
# angle = 0
# def rotating_cube():
#     global angle
#     unite = 100
#     P = [[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]]
#     P = translation_3d(P, [w / (2 * unite) - 0.5, h / (2 * unite) - 0.5, 0])
#     alpha = radians(30)
#     rad = radians(angle)

#     MT1 = [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [-5, 0, 0, 1]
#     MRz = [[cos(alpha), -sin(alpha), 0, 0], [sin(alpha), cos(alpha), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
#     MR = [[cos(rad), 0, sin(rad), 0], [0, 1, 0, 0], [-sin(rad), 0, cos(rad), 0], [0, 0, 0, 1]]
#     MRzn = [[cos(alpha), sin(alpha), 0, 0], [-sin(alpha), cos(alpha), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
#     MT2 = [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [5, 0, 0, 1]
#     M = produit_matricielle(MT1, MRz, MR, MRzn, MT2)

#     P_t = tronsformation_3d(P, M)

#     X = projection_perspective(P_t, 3)
#     X = [[x[0] * unite, x[1] * unite] for x in X]
#     connections = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]

#     axe_rotation = projection_cabinet([[5, 0, 0], [0, 9, 0]])
#     axe_rotation = [[x[0] * unite, x[1] * unite] for x in axe_rotation]

#     window.clear()
#     window.draw(aretes(X, connections))
#     window.draw(aretes(axe_rotation, [(0, 1)]), color="cyan")
#     angle += 2



# timer.timeout.connect(rotating_cube)
# timer.start(30)
# sys.exit(app.exec())

"""Aligner deux vecteur quelconque"""   
# def aligner_deux_vecteur():
#     unite = 75
#     translation = (200, 200)

#     v = (1, 2, -1)
#     n = (2, -1, 3)

#     def rotation_vers_z(vecteur: tuple):
#         a, b, c = vecteur
#         B = sqrt(b**2 + c**2)
#         A = sqrt(a**2 + b**2 + c**2)

#         Rx = [[1, 0, 0, 0], [0, c/B, b/B, 0], [0, -b/B, c/B, 0], [0, 0, 0, 1]]
#         Ry = [[B/A, 0, a/A, 0], [0, 1, 0, 0], [-a/A, 0, B/A, 0], [0, 0, 0, 1]]

#         R = produit_matricielle(Rx, Ry)
#         return R

#     Rv = rotation_vers_z(v)
#     Rn = rotation_vers_z(n)

#     Rn_inverse = list(zip(*Rn))
#     T = produit_matricielle(Rv, Rn_inverse)

#     def construire_parallelepipede(vecteur):
#         x, y, z = vecteur
#         return [
#             (0, 0, 0), (x, 0, 0), (x, y, 0), (0, y, 0),
#             (0, 0, z), (x, 0, z), (x, y, z), (0, y, z)
#         ]

#     p_V = projection_cavaliere(construire_parallelepipede(v))
#     p_N = projection_cavaliere(construire_parallelepipede(n))

#     sommets_V_T = tronsformation_3d(construire_parallelepipede(v), T)
#     p_V_T = projection_cavaliere(sommets_V_T)

#     v_V = projection_cavaliere([v])
#     v_N = projection_cavaliere([n])
#     v_V_T = projection_cavaliere(tronsformation_3d([v], T))

#     def appliquer_unite(points):
#         return [
#             (round(p[0] * unite + translation[0]),
#              round(p[1] * unite + translation[1]))
#             for p in points
#         ]

#     V = appliquer_unite(p_V)
#     N = appliquer_unite(p_N)
#     V_T = appliquer_unite(p_V_T)

#     origine = translation
#     point_v = appliquer_unite(v_V)[0]
#     point_n = appliquer_unite(v_N)[0]
#     point_v_T = appliquer_unite(v_V_T)[0]

#     connections = [
#         (0, 1), (1, 2), (2, 3), (3, 0),
#         (4, 5), (5, 6), (6, 7), (7, 4),
#         (0, 4), (1, 5), (2, 6), (3, 7)
#     ]

#     window.clear()

#     window.draw(aretes(V, connections), color="white")
#     window.draw(aretes(N, connections), color="yellow")
#     window.draw(aretes(V_T, connections), color="green")

#     window.draw(ligne_polynomial(origine, point_v), color="red")
#     window.draw(ligne_polynomial(origine, point_n), color="cyan")
#     window.draw(ligne_polynomial(origine, point_v_T), color="green")
    
# timer.timeout.connect(aligner_deux_vecteur)
# timer.start(100)
# sys.exit(app.exec())

"""Transformation autour d'un axe quelconque avec rotation_vers_z"""
"""Rotation autour d'un axe porte par le vecteur (5, 10, -3) et passe par le point A (2, 1, 0)"""
angle = 0
def transformation_axe():
    global angle

    unite = 100
    axe = (5, 10, -3)
    A = (2, 1, 0)
    P = [[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0],[0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]]
    P = translation_3d(P, [-0.5, -0.5, -0.5])

    MT1 = [[1, 0, 0, 0],[0, 1, 0, 0],[0, 0, 1, 0],[-A[0], -A[1], -A[2], 1]]
    R = rotation_vers_z(axe)
    R_inverse = [list(col) for col in zip(*R)]
    rad = radians(angle)
    D = [[cos(rad), sin(rad), 0, 0],[-sin(rad), cos(rad), 0, 0],[0, 0, 1, 0],[0, 0, 0, 1]]
    MT2 = [[1, 0, 0, 0],[0, 1, 0, 0],[0, 0, 1, 0],[A[0], A[1], A[2], 1]]
    M = produit_matricielle(MT1, R, D, R_inverse, MT2)

    P_t = tronsformation_3d(P, M)

    X = projection_cabinet(P_t)
    X = [[x[0] * unite + w / 2, x[1] * unite + h / 2]for x in X]

    axe_points = [[A[i] - 3 * axe[i] for i in range(3)],[A[i] + 3 * axe[i] for i in range(3)]]
    axe_rotation = projection_cabinet(axe_points)
    axe_rotation = [[x[0] * unite + w / 2, x[1] * unite + h / 2]for x in axe_rotation]

    connections = [(0, 1), (1, 2), (2, 3), (3, 0),(4, 5), (5, 6), (6, 7), (7, 4),(0, 4), (1, 5), (2, 6), (3, 7)]

    window.clear()
    window.draw(aretes(X, connections))
    window.draw(aretes(axe_rotation, [(0, 1)]), color="cyan")

    angle += 2


timer.timeout.connect(transformation_axe)
timer.start(70)

sys.exit(app.exec())