import pyperclip
from pynput.mouse import Controller, Listener


#print(data)

mouse = Controller()


def on_click(x, y, button, pressed):
    if pressed:
        az = pyperclip.paste()
        print(mouse.position, button, az)



with Listener(on_click=on_click) as listener:
    listener.join()


