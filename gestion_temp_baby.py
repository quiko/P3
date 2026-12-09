from microbit import *
from g18_radio_module import Message

TYPE_TEMPERATURE = 5
INTERVALLE = 4000  # ms entre deux mesures envoyées
dernier_envoi = -INTERVALLE  # premier envoi immédiat


def update():
    global dernier_envoi
    if running_time() - dernier_envoi < INTERVALLE:
        return
    dernier_envoi = running_time()

    temp = temperature()

    if temp < 16:
        danger = 4  # froid
    elif temp < 24:
        danger = 0
    elif temp < 26:
        danger = 1
    elif temp < 28:
        danger = 2
    else:
        danger = 3

    Message(str(temp) + "," + str(danger), TYPE_TEMPERATURE).send()
