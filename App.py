import customtkinter as ck
from tkinterdnd2 import TkinterDnD, DND_ALL
from Frames import TestImagesFrame
from Frames import WelcomeFrame
from Frames import ResultFrame
from Frames import IntroFrame
from PIL import Image
import matplotlib.pyplot as plt
import os
import config
from tkinter import messagebox

ck.set_appearance_mode("dark")
ck.set_default_color_theme("blue")

goardLogo = ck.CTkImage(
    light_image=Image.open(os.path.join(os.path.dirname(__file__), 'Images', 'goardlab.png')),
    dark_image=Image.open(os.path.join(os.path.dirname(__file__), 'Images', 'goardlab.png')),
    size=(120, 15)
)

class App(ck.CTk, TkinterDnD.DnDWrapper):

    def switchTabs(self, newFrame, twoPanel):
            if not self.running:
                 return
            self.currentView.grid_forget()
            self.currentView = newFrame
            self.currentView.grid(row=0, column=1, padx=10, pady=(10, 0), sticky="nsew")
            self.highlight_button()

    # Main App Window
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.TkdndVersion = TkinterDnD._require(self)
        self.running = True

        # EstrousNet Options
        config.sampleDirectory = ck.StringVar(self, value="No Images Selected")
        config.sequential = ck.BooleanVar(self, True)
        config.timesPerDay = ck.StringVar(self, "1")
        config.isStained = ck.BooleanVar(self, True)

        # Window Setup
        self.title("EstrousNet 2.0")
        self.geometry("1200x800")

        self.navframe = ck.CTkFrame(self)
        self.navframe.grid_columnconfigure((0,1,2,4,5), weight=1)
        self.navframe.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="nsw")

        self.create_nav_buttons()

        self.currentView = WelcomeFrame.WelcomeFrame(self)
        self.highlight_button()
        self.currentView.grid(row=0, column=1, padx=10, pady=(10, 0), sticky="nsew")

    # Navigation Buttons
    def create_nav_buttons(self):
        self.image = ck.CTkLabel(self.navframe, image=goardLogo, text="", width = 120)
        self.nav1 = ck.CTkButton(self.navframe, text="Welcome", command=lambda: self.switchTabs(WelcomeFrame.WelcomeFrame(self), False), anchor="center")
        self.nav2 = ck.CTkButton(self.navframe, text="Selecting Test Images", command=lambda: self.switchTabs(TestImagesFrame.TestImagesFrame(self), False), anchor="center")
        self.nav5 = ck.CTkButton(self.navframe, text="View Results", command=lambda: self.switchTabs(ResultFrame.ResultFrame(self), False), anchor="center")
        self.exit = ck.CTkButton(self.navframe, text="Exit App", command=self.exitApp, anchor="center")
        self.info = ck.CTkButton(self.navframe, text="Tutorial", command=lambda: self.switchTabs(IntroFrame.IntroFrame(self), False), anchor="center")

        self.image.grid(row=0, column=0, padx=0, pady=20, sticky="ew")
        self.nav1.grid(row=1, column=0, padx=20, pady=5, sticky="ew")
        self.info.grid(row=2, column=0, padx=20, pady=5, sticky="ew")
        self.nav2.grid(row=3, column=0, padx=20, pady=5, sticky="ew")
        self.nav5.grid(row=4, column=0, padx=20, pady=5, sticky="ew")
        self.exit.grid(row=6, column=0, padx=20, pady=5, sticky="ew")
    
    def highlight_button(self):
        self.nav1.configure(fg_color = "gray", border_color="gray")
        self.info.configure(fg_color = "gray", border_color="gray")
        self.nav2.configure(fg_color = "gray", border_color="gray")
        self.nav5.configure(fg_color = "gray", border_color="gray")
        self.exit.configure(fg_color = "#242323", border_color="#242323")
         
        if isinstance(self.currentView,WelcomeFrame.WelcomeFrame):
            self.nav1.configure(fg_color="#206ca4", border_color="#206ca4")
        elif isinstance(self.currentView, TestImagesFrame.TestImagesFrame):
            self.nav2.configure(fg_color="#206ca4", border_color="#206ca4")
        elif isinstance(self.currentView, ResultFrame.ResultFrame):
            self.nav5.configure(fg_color="#206ca4", border_color="#206ca4")
        elif isinstance(self.currentView, IntroFrame.IntroFrame):
            self.info.configure(fg_color="#206ca4", border_color="#206ca4")
    
    def exitApp(self):
        if messagebox.askyesno("Confirm", "Close the Application?"):
                if plt.get_fignums():
                    plt.close('all')
                
                self.running = False
                self.destroy()

if __name__ == "__main__":
    app = App()
    app.mainloop()