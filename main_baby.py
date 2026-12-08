from microbit import *
import radio
from g18_radio_module import Message
import gestion_eveil_baby
import gestion_biberon_baby
import gestion_temp_baby


radio.config(channel=18, group=18)
radio.on()
Message.set_key("super secret key")

VOLUME = 128
set_volume(VOLUME)

# Handshake : le bébé envoie le seed, on réessaie jusqu'à ce que le parent réponde
display.show(Image.DIAMOND_SMALL)
while not Message.establish_connection(True):
    sleep(100)
display.show(Image.YES)
sleep(500)


while True:
    gestion_eveil_baby.update()
    gestion_biberon_baby.update()
    gestion_temp_baby.update()

    sleep(20)
