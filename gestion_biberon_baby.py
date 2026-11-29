from microbit import *
from g18_radio_module import Message
import radio

radio.config(channel=18, group=18)
radio.on()
Message.set_key("super secret key") 


dose = None

while True:
    try:
        packet = Message.receive()
    except Exception:
        packet = None

    # nettoyer la memoire
    if len(Message._seen_nonces) > 5:
        Message._seen_nonces.clear()

    if packet is not None and packet.type == 3:
        try:
           dose = int(packet.content)
        except:
            pass

    if pin_logo.is_touched() and dose is not None:        
        display.scroll(str(dose) + "ml", wait=False, loop=False)
        while pin_logo.is_touched():
            sleep(20) # attend que le doigt soit retiré
    elif pin_logo.is_touched():
        display.show(Image.NO)
        while pin_logo.is_touched():
            sleep(20)
        sleep(1000)
        display.clear()


    sleep(20)