###BEBE###

from microbit import *
import radio
from g18_radio_module import Message

radio.config(channel=18, group=18)
radio.on()
Message.set_key("super secret key")

TYPE_TEMPERATURE = 5

while True:

    # Mesure de la temperature
    temp = temperature()

    # Determination du danger
    if temp < 24:
        danger = 0
    elif temp < 26:
        danger = 1
    elif temp < 28:
        danger = 2
    else:
        danger = 3

    # Envoi au parent
    Message(str(temp) + "," + str(danger), TYPE_TEMPERATURE).send()

    # Affichage de la temperature sur le bebe
    display.scroll(str(temp) + "C", wait=True)

    # Attente avant la prochaine mesure
    sleep(500)
