import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("MY_API_KEY")
if api_key:
    print("API tapildi")
    print("Acarin baslangici :", api_key[:4] + "****")
else :
    print("Acar tapilmadi")