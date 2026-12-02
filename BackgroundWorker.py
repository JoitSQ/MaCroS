from PIL import Image
import pystray
import sys

class BG:
    def __init__(self, class_1, debug_main):
        # Import class config
        from Configparser import Config

        # Text strings
        self.macros = "MaCroS"
        self.openwindow = "Open MaCroS"
        self.exit = "Exit"

        self.debug = debug_main

        # UI namespace (e.g. self.ui.variable)
        self.ui = class_1

        # Config namespace (e.g. self.config.function_call)
        self.config = Config(class_1, self.debug)

        # Variable init so pycharm stfu
        self.tray_icon = ''

        # Actiavte minimization to tray
        self.ui.window.protocol("WM_DELETE_WINDOW", self.tray_minimize)

    # Tray minimization code
    def tray_minimize(self):

        print('bg_trayed') if self.debug else 0

        # Set the UI variable (for notifs)
        self.ui.trayed = True

        # Remove the window
        self.ui.window.withdraw()

        # Init icon image
        image = Image.open(str(rf"{self.config.resource_path('Images/icon.png')}"))

        # Context menu for tray icon
        menu = pystray.Menu(
            pystray.MenuItem(self.openwindow, self.window_show),
            pystray.MenuItem(self.exit, self.exit_tray)
        )

        # Actual icon
        self.tray_icon = pystray.Icon(
            self.macros,
            image,
            self.macros,
            menu
        )

        # Put the icon in tray
        self.tray_icon.run()


    # Return the window from tray
    def window_show(self, icon):
        print('bg_untrayed') if self.debug else 0

        # Remove the tray icon
        icon.stop()

        # Reset the UI variable for notifs
        self.ui.trayed=False

        # Run the 'deiconify' code? I have zero clue it just works okay
        self.ui.window.after(0, self.ui.window.deiconify)


    # Exit the application
    def exit_tray(self, icon):
        self.debug.output.append('tray_exit')
        #
        icon.stop()
        self.ui.window.after(0, self.ui.window.destroy)

