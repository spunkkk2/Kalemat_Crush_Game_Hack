import easygui
from pathlib import Path
from PIL import Image

PICTURES_DIR = Path(__file__).parent / "kalemat_crash"

while True:
    level = easygui.integerbox("Write Level Number (1-864)","حلول كلمات كراش",upperbound=864)
    if int(level) :
        while True :
            img = PICTURES_DIR / f"{level}.jpg"
            image = Image.open(img)
            img_resized = image.resize((380, 648))
            img_resized.save(img)
            choice = easygui.buttonbox("","Level : "+str(level),image=str(img),choices=['Next Level >','Back','Exit'])
            if choice == 'Next Level >' :
                level = level+1
            elif choice == 'Exit' :
                exit()
            else :
                break
    else:
        break