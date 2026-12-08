from microbit import *
import radio
from g18_radio_module import Message
import gestion_eveil_parent
import gestion_biberon_parent
import gestion_temp_parent


radio.config(channel=18, group=18)
radio.on()
Message.set_key("super secret key")

VOLUME = 128
set_volume(VOLUME)

# Handshake : le parent attend le seed du bébé, on réessaie jusqu'à réussite
display.show(Image.DIAMOND_SMALL)
while not Message.establish_connection(False):
    sleep(100)
display.show(Image.YES)
sleep(500)

# évite un faux "perdu" si le handshake a duré plus de 15 s
gestion_eveil_parent.dernier_envoi = running_time()
gestion_eveil_parent.redessiner()


while True:
    # une seule lecture radio, puis distribution selon le type
    try:
        packet = Message.receive()
    except Exception:
        packet = None

    # Afin d'éviter la saturation de la mémoire, on vide les nonces mémorisées.
    if len(Message._seen_nonces) > 5:
        Message._seen_nonces.clear()

    if packet is not None and packet.type == 5:
        gestion_temp_parent.handle(packet)

    gestion_eveil_parent.update(packet)
    gestion_biberon_parent.update()
    gestion_temp_parent.update()

    sleep(20)
