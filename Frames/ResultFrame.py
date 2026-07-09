import customtkinter as ck
from customtkinter import filedialog
import tkinter as tk
from tkinter import ttk
from PIL import Image
import os
import config
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from NetManager import NetManager
import csv
from tkinter import messagebox
import threading

manager = NetManager()

class ResultFrame(ck.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        self.resultIndex = 0
        self.output_list = []

        # Loading Bar
        self.loading_label = tk.Label(self, text="Loading results...", fg="white", bg="#2B2B2B") 
        self.loading_label.grid(row=0, column=0, padx=20, pady=20)

        style = ttk.Style()
        style.theme_use('default')
        style.configure("blue.Horizontal.TProgressbar", troughcolor="black", background="blue", thickness=10) 

        self.progress_bar = ttk.Progressbar(self, length=200, mode='indeterminate') 
        self.progress_bar.grid(row=1, column=0, padx=20, pady=20)

        self.loading_thread = threading.Thread(target=self.loading)
        self.loading_thread.daemon = True 
        self.loading_thread.start()
        
        # Initialize Frame
        self.title = None
        self.CIheading = None
        self.augmentedImage = None
        self.confidenceGraph = None
        self.prevButton = None
        self.nextButton = None
        self.saveButton = None
        

    def loading(self):
        try:
            self.progress_bar.start()

            results = manager.preProcessData(config.sampleDirectory.get())
            
            self.output_list = [(image_path, results) for image_path, results in results.items()]

            self.after(0, self.finishLoading)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load results: {e}")
    
    def finishLoading(self):
        if self.winfo_exists():
            self.loading_label.grid_forget()
            self.progress_bar.grid_forget()
            self.updateFrame()
    
    def changeFinalLabel(self):
        # Self-Assign
        image_path, result = self.output_list[self.resultIndex]
        labels = ['Diestrus', 'Proestrus', 'Estrus', 'Metestrus']

        if(result["final_label"] != result["cyclicity_label"]):
            pred = labels[result["final_label"]]
            cyc = labels[result["cyclicity_label"]]
            print(f"The model-predicted label ({pred}) is not the same as the cyclicity label ({cyc})")
            response = messagebox.askyesno(f"{os.path.basename(image_path)}: Predicted Label Not Match Cyclicity Label", 
                                            f"Change Finalized Label from {pred} (Predicted) to {cyc} (Cyclicity)?")
            if response:
                result["final_label"] = result["cyclicity_label"]
                result["change_label"] = True
                result["check_label"] = True
                self.updateFrame()
            else:
                result["change_label"] = False
                result["check_label"] = True
                self.confidenceGraph.grid(row=2, column=1, padx=20, pady=20, sticky="ew")
                self.updateFrame()

        else:
            result["check_label"] = True

    def updateFrame(self):
            # Image and Labels
            image_path, result = self.output_list[self.resultIndex]
            confidence_ratings = result["confidence"]
            labels = ['Diestrus', 'Proestrus', 'Estrus', 'Metestrus']
            x = np.arange(len(labels))
            max_conf = max(confidence_ratings)
            if confidence_ratings.count(max_conf) > 1:
                second_conf = 	max_conf
            else:
                second_conf = float('-inf')
                for rating in confidence_ratings:
                    if rating > second_conf and rating != max_conf:
                        second_conf = rating
            
            confidence_index = (max_conf - second_conf) / (max_conf + second_conf)
            confidence_ind1 = f"{confidence_index:.4f}"
            classif_label = labels[result["final_label"]]
            classif_ind = max_conf*100
            classif_index = f"{classif_ind:.2f}"

            # Bar Graph
            fig, ax = plt.subplots(figsize=(4, 4), dpi=100)
            if result["change_label"]:
                 bar_color = '#2B2B2B'
                 CI_text = "Chose to replace predicted label with cyclicity label"
                 aug_text = f"{(classif_label)}"
                 
            else:
                 bar_color = '#206ca4'
                 CI_text = f"Confidence Interval: {(confidence_ind1)}"
                 aug_text = f"{(classif_label)}: {(classif_index)} %"
                 
            ax.bar(x, confidence_ratings, color=bar_color)

            background_color = '#2B2B2B'
            fig.patch.set_facecolor(background_color)
            ax.set_facecolor(background_color)

            ax.set_xticks(x)
            ax.set_xticklabels(labels, color='white')
            ax.set_ylabel('Confidence', color='white')
            ax.set_title('Confidence Ratings', color='white')
            ax.tick_params(axis='x', colors='white')
            ax.tick_params(axis='y', colors='white')

            plt.subplots_adjust(left=0.2, right=0.95)
            canvas = FigureCanvasTkAgg(fig, master=self)
            canvas.draw()

            # Options
            self.title = ck.CTkLabel(self, text = f"Results for {os.path.basename(image_path)}", width = 100, font=("Arial", 20, "bold"))
            self.CIheading = ck.CTkLabel(self, text = CI_text, width = 100, font = ("Arial", 17))
            self.augmentedImage = ck.CTkLabel(self, image=ck.CTkImage(light_image=Image.open(image_path),dark_image=Image.open(image_path),size = (400, 400)), 
                                              text = aug_text, compound='bottom',font=("Arial", 20))
            self.confidenceGraph = canvas.get_tk_widget()
            self.prevButton = ck.CTkButton(self, text="Previous Result", anchor="center", command=lambda: self.getPreviousResults())
            self.nextButton = ck.CTkButton(self, text="Next Result", anchor="center", command=lambda: self.getNextResults())
            self.saveButton = ck.CTkButton(self, text="Save Results", anchor="center", command=lambda: self.getSaveResults())

            self.title.grid(row=0, column=0, columnspan=2,  pady = 20, sticky="ew")
            self.CIheading.grid(row=1, column=0, columnspan=2,pady=(0,5), sticky="ew")
            self.augmentedImage.grid(row=2, column=0, padx = 20, pady = 20, sticky="ew")
            self.confidenceGraph.grid(row=2, column=1, padx = 20,  pady = 20, sticky="ew")
            self.prevButton.grid(row=3, column=0,  pady=20)
            self.nextButton.grid(row=3, column=1, pady=20)
            self.saveButton.grid(row=4, column=0, columnspan=2, pady=20)

            if self.resultIndex == 0: 
                self.prevButton.configure(state="disabled", fg_color="gray")
            else: 
                self.prevButton.configure(state="normal")
            if self.resultIndex >= len(self.output_list) - 1:
                self.nextButton.configure(state="disabled", fg_color="gray")
            else: 
                self.nextButton.configure(state="normal")
            
            # Run Cyclicity Check
            if(not result["check_label"]):
                self.after(100, self.changeFinalLabel)
    
    # Button Functionality
    def getPreviousResults(self):
            if self.resultIndex > 0:
                self.resultIndex -= 1
                self.updateFrame()
    
    def getNextResults(self):
            if self.resultIndex < len(self.output_list) - 1:
                self.resultIndex += 1
                self.updateFrame()
    
    # Save All Results in CSV
    def getSaveResults(self):
            if not self.output_list:
                return
            
            csv_file_path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")])
            if not csv_file_path:
                return
            
            with open(csv_file_path, mode='w', newline='') as csv_file:
                writer = csv.writer(csv_file)
                header = ['Image Filename'] + ['Classification'] + ['Diestrus'] + ['Proestrus'] + ['Estrus'] + ['Metestrus']
                writer.writerow(header)
                
                for image_path, result in self.output_list:
                    final_label_index = result["final_label"]
                    predicted_label = ['Diestrus', 'Proestrus', 'Estrus', 'Metestrus'][final_label_index]
                    if(not result["change_label"]):
                        formatted_ratings = [f"{rating:.2f}" for rating in result["confidence"]]
                    else:
                        formatted_ratings = [f"N/A" for rating in result["confidence"]]
                    writer.writerow([os.path.basename(image_path)] + [predicted_label] + formatted_ratings)