import torch
import torch.nn as nn
from torchvision import datasets, transforms
from transformers import ViTForImageClassification
from torch.utils.data import DataLoader
import config
import numpy as np
import cv2
from PIL import Image
from tkinter import messagebox

def convert_grayscale_to_RGB(img):
        return img.convert("L").convert("RGB")
    
def apply_clahe_and_rgb(img):
    manager = NetManager()
    return manager.applyCLAHE(img)

class NetManager():
    def __new__(cls):
        if not hasattr(cls, 'instance'):
            cls.instance = super(NetManager, cls).__new__(cls)
        return cls.instance
    
    def checkPseudoPregnancy(self, single_mouse):
        sampling_data = np.array(single_mouse)
        def conseq(num):
            indices = np.where(sampling_data == num)[0]
            if(indices.size == 0):
                return 0
            max_consecutive_ones = 1
            current_streak = 1
            
            for i in range(1, len(indices)):
                if indices[i] == indices[i - 1] + 1:
                    current_streak += 1
                else:
                    max_consecutive_ones = max(max_consecutive_ones, current_streak)
                    current_streak = 1
        
            max_consecutive_ones = max(max_consecutive_ones, current_streak)
            
            return max_consecutive_ones
        d_conseq = conseq(0)
        p_conseq = conseq(1)
        e_conseq = conseq(2)
        m_conseq = conseq(3)
        pem_arr = [p_conseq,e_conseq,m_conseq]
        if(d_conseq >= 1.5 * max(pem_arr)):
            return True
        else:
            return False
        
    def applyCLAHE(self, img):
        if img.mode != 'L':
            img = img.convert('L')

        img_gray = np.array(img)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        img_clahe = clahe.apply(img_gray)
        img_blur = cv2.GaussianBlur(img_clahe, (5, 5), 0)
        img_rgb = cv2.merge([img_blur, img_blur, img_blur])
        img_pil = Image.fromarray(img_rgb)
        return img_pil

    def preProcessData(self, file_path):
        # Preprocess Data
        stained_transform = transforms.Compose([
            transforms.Lambda(convert_grayscale_to_RGB),
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.5, 0.5, 0.5], std=[0.5, 0.5, 0.5])
        ])

        unstained_transform = transforms.Compose([
            transforms.Lambda(convert_grayscale_to_RGB),
            transforms.Lambda(apply_clahe_and_rgb),
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.5, 0.5, 0.5], std=[0.5, 0.5, 0.5])
        ])

        # Load Images
        if config.isStained:
            dataset = datasets.ImageFolder(file_path, transform=stained_transform)
        else:
            dataset = datasets.ImageFolder(file_path, transform=unstained_transform)

        dataloaders = DataLoader(dataset, batch_size=len(dataset), shuffle=False, num_workers=4)
        
        # Load Model(s)
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        if config.isStained:
            model_path = r"Stained_Model"
        else:
            model_path = r"Unstained_Model"
            
        model = ViTForImageClassification.from_pretrained(model_path)
        model.to(device).eval()
        
        single_mouse = []

        output_map = {}
        custom_order = torch.tensor([0, 3, 1, 2]).to(device)

        # Inference Loop
        with torch.no_grad():
            for inputs, labels in dataloaders:
                inputs = inputs.to(device)

                outputs = model(inputs).logits
                confidence = nn.functional.softmax(outputs, dim=1)
                reordered_conf = confidence.gather(1, custom_order.unsqueeze(0).repeat(confidence.size(0), 1))
                _, predicted = torch.max(reordered_conf, 1)

                single_mouse.extend(predicted.cpu().numpy())
                   
                for i in range(len(labels)):
                    image_path = dataset.samples[i][0]
                    predicted_label = predicted[i].item()
                    confidence_ratings = reordered_conf[i].tolist()
                    
                    output_map[image_path] = {
                        "confidence": confidence_ratings,
                        "predicted_label": predicted_label,
                        "final_label": predicted_label,
                        "check_label": True,
                        "change_label": False
                    }

            # Cyclicity + Pseudopregnancy Check
            if(config.sequential.get()):
                if(self.checkPseudoPregnancy(single_mouse)):
                    messagebox.showwarning("Abnormal cycle detected: your animal may be pseudopregnant.")
                sampling_freq = int(config.timesPerDay.get())
                mse_tolerance = 0.05

                num_categories = 4
                stages = np.arange(num_categories)


                one_cycle = np.repeat(stages, sampling_freq)
                num_repeats = int(np.ceil(len(single_mouse) / len(one_cycle)))
                archetypal_cycle = np.tile(one_cycle, num_repeats)[:len(single_mouse)]

                possible_shift = len(one_cycle)
                mse_scores = np.zeros(possible_shift)
                hard_matches = np.zeros(possible_shift)

                for shift in range(possible_shift):
                    rolled = np.roll(archetypal_cycle, shift)
                    mse_scores[shift] = np.mean((single_mouse - rolled) ** 2)
                    hard_matches[shift] = np.sum(single_mouse == rolled)

                best_mse = np.min(mse_scores)
                mse_close = np.where(np.abs(mse_scores - best_mse) <= mse_tolerance)[0]

                if len(mse_close) > 1:
                    best_shift = mse_close[np.argmax(hard_matches[mse_close])]
                else:
                    best_shift = int(np.argmin(mse_scores))

                cyclicity_labels = np.roll(archetypal_cycle, best_shift)
                
                cyc_indx = 0

                # Final Results
                for image_path, results in output_map.items():
                    results["cyclicity_label"] = cyclicity_labels[cyc_indx]
                    results["check_label"] = False
                    cyc_indx += 1

        return output_map



        