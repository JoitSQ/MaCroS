# Startup script - compile here with:
# python -m PyInstaller --onedir --onefile --windowed --add-data "Images;Images" MaCroS.py




# Imports

import tkinter as win
import threading
import time


# Class definition

from UInit import UI
from Configparser import Config
from Testing.debug_window import Debug

# Set this to get feedback on variables and threads
debug = False
# It is not currently recommended as the code is VERY janky and probably resource heavy
# Do it at your own risk

# set this to have delay on debug prints (cool looking in console)
timer = 0.1

# ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)

# Networking.ReceiveNetworkTest(Networking)

wind = win.Tk()

ui = UI(wind, debug)
config = Config(ui, debug)
config.first_boot()
Cdebug = Debug(debug)


ui.chatlist_update_incoming()
Cdebug.output.append('update_messages_ui') 
time.sleep(timer)

config.chatlist_read()
Cdebug.output.append('updated_config') 
time.sleep(timer)

time.sleep(timer)
ui.mainmenuinit()
Cdebug.output.append('initialized_menu') 

time.sleep(timer)
ui.memory.message_sorter('Myself')
Cdebug.output.append('read_messages') 

time.sleep(timer)
ui.messages_load()
Cdebug.output.append('load_messages') 

time.sleep(timer)
ui.incoming_updater()
Cdebug.output.append('update_messages_network') 

time.sleep(timer)
ui.button_updater()
Cdebug.output.append('create_buttons') 


Cdebug.output.append('start_thread_networking_receiver') 
thread = threading.Thread(target=ui.Net.receiver_network, daemon=True)
thread.start()

Cdebug.output.append('start_thread_ui_online') 
thread = threading.Thread(target=ui.online_updater(), daemon=True)
thread.start()

if debug:
    ui.debugfunc()
    Cdebug.Start_debug()


wind.mainloop()

########################################################################
