import time
from pathlib import Path
import tkinter

class MemorySync:

    def __init__(self, ui, debug_main):

        # Variable, reading messages from file and passing them down into UI
        self.messages = []

        # Message ID variable
        self.msgindex = 0

        # UI namespace (e.g. self.ui.variable)
        self.ui = ui

        # Idrk why relay IP is here but let it be ig?
        self.RELAY = 'relay_ip_here'

    # Sorts messages in  the array as wanted by UI
    def message_sorter(self, sender):

        # Clear loaded messages
        self.messages = []

        # Go line by line and fit the messages into the array
        for line in open(rf"C:\MaCroS\{sender}\history-client.txt", 'r', encoding='utf-8'):

            # Split the message by the splitter tag
            message = line.rstrip('\n').split('⁝')

            # Round the 'time' attribute of a given message up to a float point precision
            message[2] = float(message[2])

            # Add the message to the array
            self.messages.append(message)

        # Sort messages by time
        self.messages.sort(key=lambda x: float(x[2]))


    def storage_update(self):
        # Create the chat's directory if it isnt there already
        Path(rf"C:\MaCroS\{self.ui.chat[self.ui.chatid]}").mkdir(exist_ok=True)

        # Create and open the chat's history file
        history = open(rf"C:\MaCroS\{self.ui.chat[self.ui.chatid]}\history-client.txt", 'a', encoding='utf-8')

        # Get the input from the message field
        messageinput = self.ui.message.get('1.0', 'end-1c')

        # If it isn't empty, write it down into open file
        if messageinput != '':
            history.write(messageinput + f'⁝{self.msgindex}⁝{time.time()}⁝out' + '\n')

            # Clear the message field
            self.ui.message.delete('1.0', 'end-1c')

            # Increment Message counter
            self.msgindex += 1

            # Set the flag to change the UI
            self.ui.changed = True

            # Rewrite loaded messages with a new one
            self.message_sorter(self.ui.chat[self.ui.chatid])

        # Close the history file
        history.close()


    # Currently unused
    def MemoryForgor(self):
        history = open(r"C:\MaCroS\history-client.txt", 'w')
        history.close()


    def receiver_memory(self, rmssg, sender):

        Path(rf"C:\MaCroS\{sender}").mkdir(exist_ok=True)
        open(rf"C:\MaCroS\{sender}\history-client.txt", 'a', encoding='utf-8')

        rmssg = rmssg.decode('utf-8')
        if rmssg == '[@Online]': # Failsave
            return

        rmssg, sendername = rmssg.split('Σ')
        # print(rmssg)

        if rmssg != '':
            self.ui.inshadowtext = 123123
            self.msgindex += 1
            history = open(rf"C:\MaCroS\{sender}\history-client.txt", 'a', encoding='utf-8')
            history.write(rmssg + f'⁝{self.msgindex}⁝{time.time()}⁝in' + '\n')
            history.close()

        elif rmssg == '':
            pass

        self.message_sorter(sender)
        self.ui.changed=True
