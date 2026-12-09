from microbit import *
from g18_radio_module import Message
import gestion_eveil_parent
import gestion_temp_parent


FICHIER = "dose.txt"


def charger():
    # relit la dose sauvegardée lors de la session précédente (0 si aucune)
    try:
        with open(FICHIER) as fichier:
            return int(fichier.read())
    except (OSError, ValueError):
        return 0


def sauver():
    with open(FICHIER, "w") as fichier:
        fichier.write(str(dose))


dose = charger()  # ml
dernier_envoi = 0
affichage = 0  # instant où l'on redessine le visage d'état (0 = rien à faire)

TYPE_DOSE = 3
HEARTBEAT = 5000
DUREE_AFFICHAGE = 2000  # la dose reste affichée 2 s avant de revenir à l'état


def envoyer_dose():
    global dernier_envoi
    Message(str(dose), TYPE_DOSE).send()
    dernier_envoi = running_time()


def update():
    global dose, dernier_envoi, affichage

    if (
        affichage and running_time() > affichage
    ):  # fin de l'affichage temporaire de la dose : on remet le visage d'état
        affichage = 0
        gestion_eveil_parent.redessiner()

    # réinitialiser la dose total en agitant le micro:bit puis en appuyant le boutton A
    if accelerometer.was_gesture("shake"):
        display.show("?")
        button_a.get_presses()  # efface les appuis precedents
        debut = running_time()
        confirm = False
        while (
            running_time() - debut < 3000
        ):  # vérifie si le boutton A est appuiyé dans les 3 secondes
            if button_a.get_presses() > 0:
                confirm = True
                break
            sleep(20)

        if confirm:
            dose = 0
            sauver()
            display.scroll("reset")
            envoyer_dose()
            sleep(500)
        else:
            display.show(Image.NO)  # le reset a échoué
            sleep(500)
        button_a.get_presses()  # effacer tous les appuis accidentels
        button_b.was_pressed()
        accelerometer.get_gestures()
        gestion_eveil_parent.redessiner()  # redessine l'état du bébé après l'affichage de "reset" ou "NO"
        affichage = 0

    # presser le bouton A ajoute une dose de 10ml
    n = button_a.get_presses()
    if n > 0:
        dose += 10 * n
        sauver()
        display.show(str(dose))
        envoyer_dose()
        # dernier_envoi = running_time()
        affichage = running_time() + DUREE_AFFICHAGE

    # supprimer une dose de lait  en apuyant sur le boutton B
    elif button_b.was_pressed():
        dose = max(0, dose - 10)  # on ne peut pas avoir une dose négative
        sauver()
        display.show(str(dose))
        envoyer_dose()
        affichage = running_time() + DUREE_AFFICHAGE

    # toucher le logo pour lire la dose totale
    if pin_logo.is_touched():
        display.scroll(str(dose) + "ml " + gestion_temp_parent.texte())
        while pin_logo.is_touched():
            sleep(20)  # attend que le doigt soit retiré
        gestion_eveil_parent.redessiner()
        affichage = 0

    # envoyer la dose toute les 5 secondes
    if running_time() - dernier_envoi > HEARTBEAT:
        envoyer_dose()
