import tkinter as tk
import threading
import sys


class Debug:
    def __init__(self, debug):

        self.output = []
        self.output_shadow = []
        self.is_debug = debug


    def loop_debug_output(self):
        if self.is_debug:
            # print(self.output)
            for widget in self.dewin.winfo_children():
                widget.destroy()
            for prompt in self.output:
                (tk.Label(
                    self.dewin,
                    text=prompt,
                )
                .pack(
                        padx=10,
                        pady=3
                    ))
            self.output_shadow = self.output
            if 'tray_exit' in self.output:
                sys.exit()
            self.dewin.after(100, self.loop_debug_output)
    def WindowInit(self):
        self.dewin = tk.Tk()
        self.loop_debug_output()
        self.dewin.mainloop()
    def Start_debug(self):

        threading.Thread(target=self.WindowInit).start()