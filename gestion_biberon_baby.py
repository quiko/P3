from microbit import *
from g18_radio_module import Message
import gestion_eveil_baby


dose = None


def update():
    global dose
    try:
        packet = Message.receive()
    except Exception:
        packet = None

    if packet is not None and packet.type == 3:
        try:
            dose = int(packet.content)
        except ValueError:
            pass

    if pin_logo.is_touched() and dose is not None:
        display.scroll(str(dose) + "ml")
        while pin_logo.is_touched():
            sleep(20)  # attend que le doigt soit retiré
            # constatation : le pin logo est aussi considéré comme touché
            #                si on touche l'arrière en haut a gauche.
            #                à cosidérer durant présentation
        gestion_eveil_baby.redessiner()  # redessine l'état du bébé après l'affichage de la dose
    elif pin_logo.is_touched():
        display.show(Image.NO)
        while pin_logo.is_touched():
            sleep(20)
        sleep(1000)
        gestion_eveil_baby.redessiner()  # redessine l'état du bébé après l'affichage de "NO"
