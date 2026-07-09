import customtkinter as ck
import os

class IntroFrame(ck.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        if not self.master.running:
            return

        # Tutorial Page
        self.label = ck.CTkLabel(self, text="Welcome to Estrous Net 2.0!", font=("Arial", 24))
        self.label.pack(pady=20)

        intro_text = (
            "Using EstrousNet:\n\n"
            "Folder Structure for Images:\n"
            "dataset/\n"
            "├── placeholderFolder/\n"
            "│   ├── image1.jpg\n"
            "│   └── image2.jpg\n"
            "│   └── imageN.jpg\n\n"

            "“Selecting Test Images”:\n"
            "• Drag & Drop or browse the folder with images to be classified.\n"
            "• Select the 'dataset' folder (as shown above).\n"
            "• Stained vs Unstained Option: Select based on images in dataset.\n"
            "• Sequential Sampling Option: If Yes, enter # of times sampled per day.\n"
            "• Hit Run & loading bar appears.\n\n"

            "Note: If you leave the Results Tab at any time and return, the model will rerun using the selected dataset.\n\n"

            "“Results”: Displays the classification results\n"
            "• “Results for ImageFileName”\n"
            "• Confidence Interval below (based on top two predicted classes)\n"
            "• Image on left with Predicted Class (and confidence)\n"
            "• Confidence Graph on right showing model confidence across all classes\n\n"

            "Sequential Sampling Enabled:\n"
            "• If the cyclicity label and predicted label do not match, an option pops up.\n"
            "• You can change the label to the cyclicity label or keep the prediction.\n"
            "• The prompt only appears once. If chosen, graph bars disappear and final label updates.\n"
            "• Results can be saved as a CSV.\n\n"

            "Saved Results:\n"
            "• Saves predicted labels and confidence scores (N/A if cyclicity label used)\n\n"

            "Exiting:\n"
            "• Press the Exit button at any time to close the app."
        )
        
        self.textbox = ck.CTkTextbox(
            self,
            wrap="word",
            font=("Arial", 14),
            height=500,
            width=650,
            fg_color="transparent",
            border_width=0,
        )
        self.textbox.insert("1.0", intro_text)
        self.textbox.configure(state="disabled")
        self.textbox.pack(fill="both", expand=True)