from microbit import *
import music
import gestion_eveil_parent

TYPE_TEMPERATURE = 5
DUREE_ALERTE = 1500  # ms d'affichage de l'icône d'alerte

# danger 1 à 3 : trop chaud, danger 4 : trop froid (< 16 °C)
ICONES = [None, Image.SQUARE_SMALL, Image.SQUARE, Image.TRIANGLE, Image.MEH]
NOTES = [None, "b3", "c4", "d6", "c5"]

temp = None
fin_alerte = 0


def texte():
    # dernière température reçue (pour l'afficher en touchant le logo)
    if temp is None:
        return ""
    return str(temp) + "C"


def handle(packet):
    global temp, fin_alerte
    try:
        donnees = packet.content.split(",")
        temp = int(donnees[0])
        danger = int(donnees[1])
    except (ValueError, IndexError):
        return

    # pas d'alerte pendant l'alarme de chute
    if danger > 0 and not gestion_eveil_parent.chute:
        music.play([NOTES[danger]], wait=False)
        display.show(ICONES[danger])
        fin_alerte = running_time() + DUREE_ALERTE


def update():
    global fin_alerte
    if fin_alerte and running_time() > fin_alerte:
        fin_alerte = 0
        gestion_eveil_parent.redessiner()
