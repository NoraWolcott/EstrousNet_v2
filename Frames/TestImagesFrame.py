import customtkinter as ck
from customtkinter import filedialog
from tkinterdnd2 import TkinterDnD, DND_ALL
from Frames import ResultFrame
import config
import tkinter as tk

# Select Test Images Tab
class TestImagesFrame(ck.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        if not self.master.running:
            return
        def get_path(event):
            print(event.data)

        def chooseDirectory(self):
            config.sampleDirectory.set(filedialog.askdirectory())

        # Test Frames Main Code
        def updateFrame(self):
            if not self.master.running:
                return
            
            # Options
            if (config.sequential.get()):
                config.timesPerDay = tk.StringVar(value="1")
                self.label2 = ck.CTkLabel(self.optionFrame, text = "How often did you sample per day?", justify="left")
                self.entry2 = ck.CTkEntry(self.optionFrame, placeholder_text="Times Per Day (Numerical)", textvariable=config.timesPerDay, width=100)
            
                self.runButton.grid_forget()

                self.stain_label.grid(row=0, column=0, padx=20, pady=(10, 5), columnspan=2, sticky="w")
                self.stained_option.grid(row=1, column=0, padx=(45, 0), sticky="ne")
                self.unstained_option.grid(row=1, column=1, padx=(10, 0), sticky="ne")
                self.label1.grid(row=2, column=0, padx=20, pady=(25, 20), columnspan=2, sticky="wen")
                self.optionNo1.grid(row=3, column=0, padx=(45,0), sticky="ne")
                self.optionYes1.grid(row=3, column=1, padx=(10,0), sticky="ne")
                self.label2.grid(row=4, column=0, padx=20, pady=(20,10), columnspan=2, sticky="wen")
                self.entry2.grid(row=5, column=0, pady=0, columnspan=2, sticky="n")
                self.runButton.grid(row=6, column=0, pady=20, columnspan=2)
            else:
                if hasattr(self, 'label2'):
                    self.label2.grid_forget()
                    self.entry2.grid_forget()
                    self.runButton.grid_forget()
                
                self.stain_label.grid(row=0, column=0, padx=20, pady=(10, 5), columnspan=2, sticky="w")
                self.stained_option.grid(row=1, column=0, padx=(45, 0), sticky="ne")
                self.unstained_option.grid(row=1, column=1, padx=(10, 0), sticky="ne")
                self.label1.grid(row=2, column=0, padx=20, pady=(50, 20), columnspan=2, sticky="wn")
                self.optionNo1.grid(row=3, column=0, padx=(25,0), sticky="ne")
                self.optionYes1.grid(row=3, column=1, padx=0, sticky="ne")
                self.runButton.grid(row=4, column=0, pady=(50,0), padx = (0,20), columnspan=2)

        # Options Setup
        if isinstance(config.sampleDirectory, tk.StringVar):
            directory = config.sampleDirectory.get()  
        else:
            directory = config.sampleDirectory
        if directory is None or directory == "No Images Selected":
            directory = "N/A"
        textHolder = f"Import your test images\nCurrent Directory: {directory}"
        self.label = ck.CTkLabel(self, text = textHolder, justify="center", font=("Arial",16))

        self.entry_label = ck.CTkLabel(self, text=f"Drag & Drop Below OR Click Below to Browse", justify="center", font=("Arial",12))
        self.entry = ck.CTkEntry(self, textvariable=config.sampleDirectory, width = 250, height = 250, corner_radius=30, state="disabled", justify='center')
        self.entry.drop_target_register(DND_ALL)
        self.entry.dnd_bind("<<Drop>>", get_path)
        self.entry.bind("<1>", chooseDirectory)

        self.optionStainFrame = ck.CTkFrame(self, fg_color = "transparent", border_width=0)
        self.stain_label = ck.CTkLabel(self.optionStainFrame, text="Are the samples stained?", justify="left")

        self.stained_option = ck.CTkRadioButton(
            self.optionStainFrame, text="Stained", variable=config.isStained, value=True
        )
        self.unstained_option = ck.CTkRadioButton(
            self.optionStainFrame, text="Unstained", variable=config.isStained, value=False, state="disabled"
        )

        self.optionFrame = ck.CTkFrame(self, fg_color = "transparent", border_width=0)
        self.label1 = ck.CTkLabel(self.optionFrame, text = "Did you sample sequentially?", justify="left")

        self.optionYes1 = ck.CTkRadioButton(self.optionFrame, text="Yes", variable=config.sequential, value=True, command=lambda: updateFrame(self))
        self.optionNo1 = ck.CTkRadioButton(self.optionFrame, text="No", variable=config.sequential, value=False, command=lambda: updateFrame(self))
        
        self.runButton = ck.CTkButton(self.optionFrame, text="Run EstrousNet", anchor="center", command=lambda: master.switchTabs(ResultFrame.ResultFrame(master), False))

        updateFrame(self)

        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=2)
        self.entry_label.grid(row=1,column=0,padx=20,pady=(0,0),stick="ew")
        self.entry.grid(row=2, column=0, padx=20, pady=(0,20), sticky="ew")
        self.optionStainFrame.grid(row=1, column=1, padx=10, pady=(10, 5), sticky="nsew")
        self.optionFrame.grid(row=2, column=1, padx=10, pady=(0, 0), sticky="nsew")