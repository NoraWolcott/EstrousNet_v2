# ReadME
## EstrousNet Preparation:
* Create a Python environment with Python v3.11.5
* Run pip install -r dependencies.txt <br />
Note: dependencies.txt is derived from a venv. If using another virtual environment tool (i.e. Conda, etc.) please make sure to use the correct format (for the information in the file) for installing a list of dependencies and specific python version for your specific environment.
* download Stained_Models and Unstained_Model folders.
* Place in EstrousNet2.0 Folder so folder structure looks like this:<br />
    EstrousNet2.0/<br />
    ├──Frames/<br />
          ├──Images/<br />
          ├──NetManager.py<br />
          ├──App.py<br />
          ├──config.py<br />
          ├──dependencies.txt<br />
          ├──Stained_Model/<br />
          └──Unstained_Model/<br />

## Running EstrousNet:<br />
1. Activate Python environment
2. Open preferred IDE or run in Command Prompt/Terminal
3. Navigate to the directory where App.py is located (EstrousNet2.0)
4. Run command: python App.py

## Using EstrousNet:
**A. Folder Structure:**
First, the images to be analyzed should be in this specific folder structure:<br />
dataset/<br />
├── placeholderFolder/<br />
│   ├── image1<br />
│   ├── image2<br />
│   └── imageN<br />
  1. In a specified dataset folder (named anything), create a placeholder folder (does not need to have any organization/meaning, only for EstrousNet to work correctly). <br />
  2. Place your images to be classified in this placeholder folder. The dataset folder should have no other direct subfolders/files apart from the placeholder class folder.<br />
  3. Then, go to the “Selecting Test Images” tab.<br />

**B. “Selecting Test Images”:** Drag and drop or click to browse for the dataset folder with the placeholder class in it. Select the dataset folder to upload. If sampled sequentially, enter the number of times sampled per day. After entering/choosing the necessary options, press run.<br />
_Note: The program may take some time to finish, depending on the size of the dataset, so be patient!_
* After completion, the “View Results” tab should automatically open.

**C. “Results”:** This tab displays the classification results. 
* The Image is shown on the left, with the confidence index header and confidence rating graph on the right.
* If sampled sequentially, a cyclicity label was also calculated based on this sampling.
  
* _Sequential Sampling Enabled:_ If the cyclicity label and predicted label do not match, an option will pop up to change the label to the cyclicity label or keep it as is. Look at the corresponding confidence graph and predicted label, and decide whether to keep the label or change it to the cyclicity label (as described in the prompt window).
  * Remember: this option only shows up once. If chosen, the bar graph bars will disappear, and the final label will be updated to the cyclicity label. 

* Results can be saved as a CSV.

**D. Saved Results:**
* Confidence probabilities for each classification will be saved as N/A if the finalized classification was set based on the classification calculated based on cyclicity. Otherwise, they will appear as normally calculated by the EstrousNet model.

**E. Exiting:**
* Press the exit button at any point to exit out of the app.
