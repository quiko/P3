###PARENT###

from microbit import *
import music
import radio
from g18_radio_module import Message

radio.config(channel=18, group=18)
radio.on()
Message.set_key("super secret key")

TYPE_TEMPERATURE = 5


def alerte(danger):

    if danger == 0:
        display.show(Image.HAPPY)

    elif danger == 1:
        music.play(['b3'])
        display.show(Image.SQUARE_SMALL)
        sleep(500)
        display.clear()

    elif danger == 2:
        music.play(['c4'])
        display.show(Image.SQUARE)
        sleep(300)
        display.clear()

    elif danger == 3:
        music.play(['d6'])
        display.show(Image.TRIANGLE)
        sleep(100)
        display.clear()


# Reception continue des temperatures
while True:

    try:
        packet = Message.receive()
    except Exception:
        packet = None

    # Vider les anciens numeros de messages
    if len(Message._seen_nonces) > 5:
        Message._seen_nonces.clear()

    if packet is not None and packet.type == TYPE_TEMPERATURE:

        donnees = packet.content.split(",")

        temp = int(donnees[0])
        danger = int(donnees[1])

        # Afficher la temperature
        display.scroll(str(temp) + "C", delay = 200)

        # Declencher l'alerte
        alerte(danger)
