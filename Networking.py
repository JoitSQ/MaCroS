import socket
from tkinter import messagebox
from winotify import Notification


class Networking:

    def __init__(self, ui, memory, debug_main):

        # Set environment variables

        # Who sent the message to you?
        self.sender = ''

        # UI flag for changing the window to avoid tkinter freezes
        self.receivedmsg = False

        # This gets overriden, here for PyCharm to stfu
        self.PORT = 1
        self.HOST = 'localhost'

        # UI namespace (e.g. self.ui.variable)
        self.ui = ui

        # Relay IP
        self.RELAY = 'relay_ip_here'

        # MemoryController namespace (e.g. self.memory.function_call)
        self.memory = memory

    # I need to absolutely rewrite the entirety of this code and memory controller probably
    # please stay out for now while I sort this out

    def sender_network(self):
        # Set the port
        self.PORT = 1   # [CHANGE WHEN DEPLOYING RELAY]

        # Destination username parse
        client = self.ui.chat[self.ui.chatid]

        # Is sending in saved messages?
        saved = True if self.ui.chat[self.ui.chatid]==self.HOST else False

        # Is the message field empty?
        if self.ui.message.get('1.0', 'end-1c') != '':

            # If not:

            # If not sending in saved messages:
            if not saved:

                # Try connecting and sending
                try:
                    # Connecting to the relay
                    with (socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as s:

                        # If no succesful ping in 1000ms (1s) timeout an error
                        s.settimeout(1)

                        # Actual connecting attempt
                        s.connect((self.RELAY, self.PORT))

                        # Try sending the packet of following format:
                        # WhoAmI // [Message] // Destination
                        s.sendall(bytes(self.ui.username + 'Σ', 'utf-8') + bytes(self.ui.message.get('1.0', 'end-1c'), 'utf-8') + bytes('Σ', 'utf-8') + bytes(client, 'utf-8'))

                        # Check for 'Success' answer
                        chk = s.recv(1024)

                        # If there is an answer check for match:
                        if chk==b'Rec':
                            # If matches, update the file
                            self.memory.storage_update()

                        else:
                            # If doesn't, show the outdated message
                            messagebox.showerror('Oops!', 'Client outdated!')

                # If at any given point in the code above does relay disconnect, show the 'Relay unreachable' error
                except OSError as e:
                    messagebox.showerror('Oops!', f'Relay unreachable! \n {e}')

            # If sending in saved messages, update the text file
            else:
                self.memory.storage_update()


    def receiver_network(self):

        # Set the hosting parameters to which the relay will connect

        self.PORT = 1 # [CHANGE WHEN DEPLOYING RELAY]
        self.HOST = '0.0.0.0' # Listens for pings on every IP adress the machine has

        # Start listening for incoming packets
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind((self.HOST, self.PORT))
            s.listen()

            # When packet found:
            while True:

                # Connect to relay
                conn, addr = s.accept()
                with conn:

                    # Receive the data
                    data = conn.recv(4096)
                    # Change the flag for UI to change
                    self.receivedmsg = True

                    # Decode the message from byte stream to text
                    mssg = data.decode('utf-8')

                    # Split the message on 'Σ' to get packet's metadata
                    sender, mssg, senderip = mssg.split('Σ')

                    # Set sender to check whether he is in contacts already or not
                    self.sender=sender if sender != self.RELAY else 'undefined'

                    # It's probably not rational doing this online ping packet
                    # bc of the user's input

                    # They can easily type [@Online] themselves
                    # Gotta change that a while later when i have a stable
                    # networking system

                    # If the packet isnt an online ping:
                    if "[@Online]" not in data.decode('utf-8'):

                        # Write the message to memory
                        self.memory.receiver_memory(data, self.sender)

                        # Send confirmation packet
                        conn.send(b'Rec')

                        # If application is minimized to tray or the sender is not an open chat:
                        if self.ui.trayed or sender!=self.ui.chat[self.ui.chatid]:

                            # Show notofication for the message
                            Notification(app_id='MaCroS', title="You've got mail!", msg=f'{sender}: {mssg}').show()

                    # If the packet is an online ping:
                    if '[@Online]' in data.decode('utf-8'):

                        # Exhange online status
                        conn.send(b'[@Online]')


    def is_online_networking(self, client):

        # If the chat isnt 'Saved Messages',
        if client != self.ui.chat[0]:

            # Try to send an online ping
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    # Timeout after 200ms
                    s.settimeout(.2)

                    # Connecting to the relay
                    s.connect((self.RELAY, self.PORT))

                    # Sending an online ping in following format:
                    # WhoAmI // AreYouOnline // Destination
                    s.send(bytes(self.ui.username, 'utf-8') + bytes('Onlineλ', 'utf-8') + bytes('Σ', 'utf-8') + bytes(client, 'utf-8'))

                    # If received confirmation, return True
                    if b'ConfirmedOnlineSentBack' in s.recv(1024):
                        return True

            # If at any given point relay drops the connection, return False
            # It doesn't really matter what's the fault, client is unreachable and the point of this code is to
            # show it to user, not to explain why
            except (ConnectionRefusedError, TimeoutError, OSError):
                return False

        # I believe this is unused? There is a check in the UI segment of 'Online checker' but i dont think it executes properly
        else:
            return 'hide'