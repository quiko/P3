from microbit import *
import radio
from g18_radio_module import Message
import gestion_eveil_parent
import gestion_biberon_parent
import gestion_temp_parent


BASE_KEY = "super secret key"

radio.config(channel=18, group=18)
radio.on()
Message.set_key(BASE_KEY)

# Volume des sons et musiques : 0 (muet) à 255 (maximum)
VOLUME = 128
set_volume(VOLUME)

# Handshake : le parent attend le seed du bébé, on réessaie jusqu'à réussite.
# Une fois la nouvelle clé en place, le bébé doit envoyer un premier message
# (état du bébé) avec cette clé. Sinon, c'est que le bébé n'a pas reçu la
# réponse : on revient à la clé de départ et on recommence.
premier_paquet = None
while premier_paquet is None:
    Message.set_key(BASE_KEY)
    display.show(Image.HEART)
    if Message.establish_connection(False):
        debut = running_time()
        while premier_paquet is None and running_time() - debut < 10000:
            premier_paquet = Message.receive()
            sleep(20)
display.show(Image.YES)
sleep(500)

# évite un faux "perdu" si le handshake a duré plus de 15 s
gestion_eveil_parent.dernier_envoi = running_time()
gestion_eveil_parent.redessiner()


while True:
    # une seule lecture radio, puis distribution selon le type
    if premier_paquet is not None:
        packet = premier_paquet  # paquet reçu pendant la vérification du handshake
        premier_paquet = None
    else:
        try:
            packet = Message.receive()
        except Exception:
            packet = None

    if packet is not None and packet.type == 5:
        gestion_temp_parent.handle(packet)

    gestion_eveil_parent.update(packet)
    gestion_biberon_parent.update()
    gestion_temp_parent.update()

    sleep(20)
