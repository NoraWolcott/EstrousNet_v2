import customtkinter as ck
from PIL import Image
from pathlib import Path

class WelcomeFrame(ck.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        if not self.master.running:
            return
        
        # Base path to the Images folder
        images_path = Path(__file__).parent.parent / "Images"

        logo_path = images_path / "estrousnet.png"
        filler_path = images_path / "filler.jpg"

        # Load images
        logo_img = Image.open(logo_path)
        filler_img = Image.open(filler_path)

        # --- Preserve aspect ratio manually ---
        target_height = 300  # desired display height
        width, height = filler_img.size
        aspect_ratio = width / height
        target_width = int(target_height * aspect_ratio)

        # Logo image (fixed width/height)
        CtkImg = ck.CTkImage(
            light_image=logo_img,
            dark_image=logo_img,
            size=(360, 45)
        )

        # Filler image (scaled proportionally)
        CtkImg2 = ck.CTkImage(
            light_image=filler_img,
            dark_image=filler_img,
            size=(target_width, target_height)
        )

        # Labels
        self.image = ck.CTkLabel(self, image=CtkImg, text="", width=440)
        self.image1 = ck.CTkLabel(self, image=CtkImg2, text="")
        self.label = ck.CTkLabel(self, text="EstrousNet v2.0", width=100)

        # Layout
        self.grid_columnconfigure((0, 1, 2, 3), weight=1)
        self.image.grid(row=0, column=0, padx=0, pady=20)
        self.image1.grid(row=1, column=0, padx=0, pady=20)
        self.label.grid(row=2, column=0, padx=0, pady=20)







