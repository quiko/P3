from microbit import *
import radio
from g18_radio_module import Message
import gestion_eveil_parent
import gestion_biberon_parent



radio.config(channel=18, group=18)
radio.on()      
Message.set_key("super secret key")


while True:
    gestion_eveil_parent.update()
    gestion_biberon_parent.update()
    
    sleep(20)