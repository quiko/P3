from microbit import *
from g18_radio_module import Message
import radio   

radio.config(channel=18, group=18)
radio.on()
Message.set_key("super secret key")


dose = 0 #ml
dernier_envoi = 0

TYPE_MESSAGE = 3
HEARTBEAT = 5000

while True:

    # réinitialiser la dose total en agitant le micro:bit puis en appuyant le boutton A
    if accelerometer.was_gesture("shake"):
        display.show("?")
        button_a.get_presses() # efface les appuis precedents
        debut = running_time()
        confirm = False
        while running_time() - debut < 3000: # vérifie si le boutton A est appuiyé dans les 3 secondes
            if button_a.get_presses() > 0:
                confirm = True
                break
            sleep(20)

        if confirm:
            dose = 0
            display.scroll("reset")
            Message(str(dose), TYPE_MESSAGE).send()
            dernier_envoi = running_time()
            sleep(500)
        else:
            display.show(Image.NO)
            sleep(500)
        button_a.get_presses() # effacer tous les appuis accidentels
        button_b.was_pressed()
        accelerometer.get_gestures()  

    # presser le bouton A ajoute une dose de 10ml
    n = button_a.get_presses()
    if n > 0 :
        dose += 10 * n
        display.show(str(dose))
        Message(str(dose), TYPE_MESSAGE).send()
        dernier_envoi = running_time()
    
    # supprimer une dose de lait  en apuyant sur le boutton B  
    elif button_b.was_pressed():
        dose = max(0, dose - 10)  # on ne peut pas avoir une dose négative
        display.show(str(dose))
        Message(str(dose), TYPE_MESSAGE).send()
        dernier_envoi = running_time()

    # toucher le logo pour lire la dose totale
    if pin_logo.is_touched():        
        display.scroll(str(dose) + "ml", wait=False, loop=False)
        while pin_logo.is_touched():
            sleep(20) # attend que le doigt soit retiré

    # envoyer la dose toute les 5 secondes
    if running_time() - dernier_envoi > HEARTBEAT:
        Message(str(dose), TYPE_MESSAGE).send()
        dernier_envoi = running_time()

    sleep(20)
        
       




