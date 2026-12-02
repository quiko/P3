from microbit import *
import radio
from g18_radio_module import Message
import gestion_eveil_baby 
import gestion_biberon_baby



radio.config(channel=18, group=18)
radio.on()      
Message.set_key("super secret key")



while True:
    gestion_eveil_baby.update()
    gestion_biberon_baby.update()

    sleep(20)