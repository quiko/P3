from microbit import *
from g18_radio_module import Message
import music


etat_affiche = None
chute = False  # pour indiquer si une chute a été détectée

display.show(Image.ASLEEP)
dernier_envoi = running_time()


def update(packet):
    global dernier_envoi, etat_affiche, chute

    # Le paquet est lu une seule fois dans main_parent.py puis distribué.

    if (
        packet is not None and packet.type == 2
    ):  # si le message est de type état du bébé
        etat_bebe = packet.content

        if etat_bebe in ("calme", "agite", "tres agite", "chute"):
            dernier_envoi = (
                running_time()
            )  # on a reçu un message du bébé, on met à jour le dernier envoi

        if etat_bebe == "chute":
            if not chute:  # le bébé envoie "chute" deux fois
                chute = True
                display.show(Image.SKULL)
                music.play(music.WAWAWAWAA, wait=False)

        elif (
            etat_bebe in ("calme", "agite", "tres agite")
            and etat_bebe != etat_affiche
            and not chute
        ):
            if etat_bebe == "calme":
                display.show(Image.HAPPY)
                music.stop()
            elif etat_bebe == "agite":
                display.show(Image.SAD)
                music.play(music.PYTHON, wait=False)
            elif etat_bebe == "tres agite":
                display.show(Image.ANGRY)
                music.play(music.BADDY, wait=False)
            etat_affiche = etat_bebe
    # le parent appuie sur A après une chute : on acquitte l'alarme
    if chute and button_a.get_presses() > 0:
        chute = False
        music.stop()
        display.show(Image.ASLEEP)
        etat_affiche = None

    if (
        running_time() - dernier_envoi > 15000 and etat_affiche != "perdu" and not chute
    ):  # pas de messages depuis 15 secondes
        display.show(Image.CONFUSED)
        music.stop()
        etat_affiche = "perdu"


def redessiner():
    if etat_affiche == "calme":
        display.show(Image.HAPPY)
    elif etat_affiche == "agite":
        display.show(Image.SAD)
    elif etat_affiche == "tres agite":
        display.show(Image.ANGRY)
    elif etat_affiche == "perdu":
        display.show(Image.CONFUSED)
    elif chute:
        display.show(Image.SKULL)
    else:
        display.show(Image.ASLEEP)
