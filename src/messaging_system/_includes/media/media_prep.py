from pillow_heif import register_heif_opener 
from PIL import Image 

import requests, base64, io 

#call such that pillow knows what HEIC is 
register_heif_opener() 

#function to convert image types to JPEG
def convert_to_jpeg(image_bytes: bytes) -> bytes:
    image: Image.Image = Image.open(io.BytesIO(image_bytes)) 

    rgb_image: Image.Image = image.convert("RGB") 

    buffer: io.BytesIO = io.BytesIO() 

    rgb_image.save(buffer, format="JPEG")
    
    return buffer.getvalue()

#prepare media for pass to model
def prepare_media(media_url: str) -> tuple:
    if(not media_url):
        print(f"Media prep error: no media url was give!")
        raise
    
    #request to download media, from media_url
    http_response: requests.Response = requests.get(media_url, timeout=30)
    
    #error check
    try:
        http_response.raise_for_status()
    except requests.exceptions.HTTPError as error:
        print(f"HTTP Error: {error}")
        raise

    #extract media
    media_bytes: bytes = http_response.content
    content_type: str = http_response.headers.get("Content-Type", "")
    media_type: str = content_type.split(";")[0]
    
    #media type check
    if(not media_type.startswith("image/") and not media_type.startswith("video/")):
        raise ValueError(f"MEDIA PREP ERROR: not an image or video, content type was {content_type}")
    
        
    #convert images to jpeg that are not in safe types
    safe_types: list[str] = ["image/jpeg", "image/png", "image/gif", "image/webp"]
    if(media_type.startswith("image/") and media_type not in safe_types): 
    
        #convert to jpeg with error checking
        try:
            media_bytes = convert_to_jpeg(media_bytes)
        except Exception as error:
            print(f"ERROR: Media type was not in SAFE_TYPES AND, could NOT convert type {media_type} to JPEG")
            raise

        media_type = "image/jpeg"

    #create data url and data
    encoded_bytes: bytes = base64.b64encode(media_bytes) 
    media_data: str = encoded_bytes.decode("utf-8") 
    data_url: str = f"data:{media_type};base64,{media_data}"
    

    if(media_type.startswith("image/")):
        return (data_url, "i")

    return (data_url, "v")


