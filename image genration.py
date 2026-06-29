import requests
from PIL import Image,ImageEnhance,ImageFilter
from io import BytesIO
from config import HF_API_KEY
from datetime import datetime
import time


MODELS=[
    
"black-forest-labs/FLUX.1-schnell",

"stabilityai/stable-diffusion-xl-base-1.0",

"stable-diffusion-v1-5/stable-diffusion-v1-5",

"CompVis/stable-diffusion-v1-4",
]
Headers={"Authorization":f"Bearer {HF_API_KEY}","Accept":"image/png"}

def generate_image_from_text(prompt):
    payload={"inputs":prompt}
    last_err=None
    
    for model in MODELS:
        url=f"https://router.huggingface.co/hf-inference/models/{model}"
        for attempt in range(3):
            r=requests.post(url,headers=Headers,json=payload,timeout=120)
            ct=(r.headers.get("content-type") or "").lower()
            if r.status_code==503 and "application/json" in ct:
                wait=int(r.json().get("estimated_time",5))
                time.sleep(wait+1)
                continue
            if r.status_code==200 and "application/json" not in ct:
                return Image.open(BytesIO(r.content)).convert("RGB")
def post_process_image(image):

    # Increase image brightness by 20%
    image = ImageEnhance.Brightness(image).enhance(1.2)

    # Increase image contrast by 30%
    image = ImageEnhance.Contrast(image).enhance(1.3)

    # Apply Gaussian blur and return the image
    return image.filter(ImageFilter.GaussianBlur(radius=2))

def main():
    print("Welcome to post processing magic workshop type exit to quit")
    while True:
        prompt=input("enter a description of the image or exit to quit").lower().strip()
        if prompt=="exit":
            break
        print("Generating image.....")
        a=generate_image_from_text(prompt)
        print("applying post processing effect")
        b=post_process_image(a)
        b.show()
        c=input("do you want to save yes/no")
        if c=="yes":
            filename=input("enter the filename to which it should be saved")
            b.save(f"{filename}.png")
            print("Image saved!!")
main()



        
            
        