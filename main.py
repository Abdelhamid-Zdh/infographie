import os

from api import projection_perspective
os.environ["QT_QPA_PLATFORM"] = "xcb"

import sys
from math import cos, radians, sin
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer
from datetime import datetime
from math import cos, sin, radians

from api import *

from renderer import DrawingWindow


test_api = "--test-api" in sys.argv
if test_api:
    sys.argv.remove("--test-api")

app = QApplication(sys.argv)

window = DrawingWindow()
window.show()
h = window.height()
w = window.width()

# Horloge
centre = (w//2, h//2)
rayon = h//2 - int(h*.05)
cadre = cercle_bresenhan(centre, rayon)
n = ligne_polynomial(
    (w // 2, h // 2 - rayon + 15),
    (w // 2, h // 2 - rayon + 40)
)

aiguille_h = ligne_polynomial(centre, (w // 2, h // 2 - rayon // 3))
aiguille_m = ligne_polynomial(centre, (w // 2, h // 2 - rayon + 25))
aiguille_s = ligne_polynomial(centre, (w // 2, h // 2 - rayon + 25))



def afficher_2d():
    window.clear()

    def dessiner(points, couleur):
        window.draw([(round(x), round(y)) for x, y in points], couleur)

    couleurs = ("cyan", "yellow", "magenta")
    rayon = max(8, min(w // 14, h // 12))
    centres = ((w // 6, h // 3), (w // 2, h // 3), (5 * w // 6, h // 3))

    dessiner(ligne_bresenhan((20, 35), (w // 3, 55)), "white")
    dessiner(ligne_polynomial((20, 65), (w // 3, 90)), "gray")
    dessiner(symetrie((8, 0), centres[1]), "red")

    for centre, couleur, cercle in zip(
        centres,
        couleurs,
        (cercle_bresenhan, cercle_trigonometrique, cercle_polynomial),
    ):
        dessiner(cercle(centre, rayon), couleur)

    largeur = max(10, min(w // 18, h // 10))
    hauteur = max(8, rayon // 2)
    centres_ellipses = tuple((x, 2 * h // 3) for x, _ in centres)
    for couleur, ellipse, centre_ellipse in zip(
        couleurs,
        (ellipse_polynomial, ellipse_trigonometrique, ellipse_bresenhan),
        centres_ellipses,
    ):
        points = ellipse((0, 0), largeur, hauteur)
        dessiner([(x + centre_ellipse[0], y + centre_ellipse[1]) for x, y in points], couleur)

    segment = ligne_polynomial((w // 2, 4 * h // 5), (w // 2 + rayon, 4 * h // 5))
    dessiner(segment, "cyan")
    dessiner(rotate(segment, (w // 2, 4 * h // 5), 45), "white")

    matrice = matric_t(
        ((0, 0), (40, 30)),
        ((w // 3, h // 2), (2 * w // 3, 3 * h // 4)),
    )
    rectangle = transforme([(0, 0), (40, 0), (40, 30), (0, 30)], matrice)
    for i, point in enumerate(rectangle):
        suivant = rectangle[(i + 1) % len(rectangle)]
        segment_rectangle = ligne_polynomial(
            (round(point[0]), round(point[1])),
            (round(suivant[0]), round(suivant[1])),
        )
        dessiner(segment_rectangle, "green")
    print("Produit matriciel:", produit_matrice([[1, 2]], [[3], [4]]))

    intersection = dichotomie_intersection(
        ((w // 8, h // 2), (7 * w // 8, h // 2)),
        ((w // 2, h // 3), (w // 2, 2 * h // 3)),
    )
    if intersection is not None:
        dessiner([intersection], "red")

    print("Mise à jour de l'heure:", update_time(11, 59, 59))
    print("Intersection des segments:", intersection)

def aretes(sommets_2d):
    points = []
    aretes = [
            (0, 1), (1, 2), (2, 3), (3, 0),
            (4, 5), (5, 6), (6, 7), (7, 4),
            (0, 4), (1, 5), (2, 6), (3, 7),
    ]
    for debut, fin in aretes:
        point_debut = tuple(round(coord) for coord in sommets_2d[debut])
        point_fin = tuple(round(coord) for coord in sommets_2d[fin])
        points.extend(ligne_polynomial(point_debut, point_fin))
    return points


def cube():
    w = window.width()
    h = window.height()
    cote = 100
    demi_cote = cote // 2
    sommets_3d = [
        (0, 0, 0, 1), (cote, 0, 0, 1),
        (cote, cote, 0, 1), (0, cote, 0, 1),
        (0, 0, cote, 1), (cote, 0, cote, 1),
        (cote, cote, cote, 1), (0, cote, cote, 1),
    ]
    angle = 0

    def animer_cube():
        nonlocal angle
        theta = radians(angle)
        rotation_alpha_vers_y = [
            [cos(45), sin(45), 0, 0],
            [-sin(45), cos(45), 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1],
        ] 
        translation_vers_origine = [
            [1, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 1, 0],
            [70, 0, 0, 1],
        ]
        rotation_y = [
            [cos(theta), 0, sin(theta), 0],
            [0, 1, 0, 0],
            [-sin(theta), 0, cos(theta), 0],
            [0, 0, 0, 1],
        ]
        rotation_y_vers_alpha = [
            [cos(-45), sin(-45), 0, 0],
            [-sin(-45), cos(-45), 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1],
        ]
        translation_vers_centre = [
            [1, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 1, 0],
            [-70, 0, 0, 1],
        ]
        # matrice_transformation = produit_matrice(
        #     produit_matrice(translation_vers_origine, rotation_y),
        #     translation_vers_centre,
        # )
        matrice_transformation = produit_matrice(
            produit_matrice(
                produit_matrice(
                    translation_vers_origine,
                    rotation_y
                ),
                rotation_y_vers_alpha
            ),
            translation_vers_centre
        )   
        sommets_tournes = [produit_matrice([point], matrice_transformation)[0] for point in sommets_3d]
        sommets_3d_tournes = [point[:3] for point in sommets_tournes]
        sommets_2d = projection_cavaliere(sommets_3d_tournes, angle=45, k=.5)
        sommets_2d = [(x + w // 2, y + h // 2) for x, y in sommets_2d]

        window.clear()
        window.draw(aretes(sommets_2d), "white")
        angle = (angle + 2) % 360

    timer.timeout.connect(animer_cube)
    timer.start(30)
    animer_cube()

def static():
    cote = 100
    sommets_3d = [
        (0, 0, 0, 1), (cote, 0, 0, 1),
        (cote, cote, 0, 1), (0, cote, 0, 1),
        (0, 0, cote, 1), (cote, 0, cote, 1),
        (cote, cote, cote, 1), (0, cote, cote, 1),
    ]
    sommets_3d = [point[:3] for point in sommets_3d]
    sommets_2d = projection_perspective(sommets_3d, d=-100)
    window.draw(aretes(sommets_2d), "white")

def horloge():
    window.clear()

    window.draw(cadre, "#F7EAD5")    

    for i in range(12):
        window.draw(rotate(n, centre, (360/12)*i), "#F7EAD5")

    now = datetime.now()
    angle_h = ((now.hour % 12) + now.minute / 60) * 30
    angle_m = (now.minute + now.second / 60) * 6
    angle_s = now.second * 6

    window.draw(rotate(aiguille_h, centre, angle_h))
    window.draw(rotate(aiguille_m, centre, angle_m))
    window.draw(rotate(aiguille_s, centre, angle_s), "gray")

t = 1
timer = QTimer()
if t == 0:
    afficher_2d()
elif t == 1:
    cube()
else:
    timer.timeout.connect(horloge)
    timer.start(1000)
    horloge()


sys.exit(app.exec())

