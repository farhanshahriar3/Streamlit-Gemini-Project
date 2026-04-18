import google.genai as genai
from dotenv import load_dotenv
import os

from PIL import Image
import io
from gtts import gTTS



load_dotenv()
my_api_key = os.getenv("GEMINI_API_KEY")



client = genai.Client(api_key=my_api_key)


def note_genarator(images):
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=[images, "summarize the picture in note format at max 100 words"]
        )
        return response.text 


def audio_transcription(text):
        speech = gTTS(text,lang="en",slow = False)

        audio_buffer = io.BytesIO()
        speech.write_to_fp(audio_buffer)


        return audio_buffer

def quiz_generator(images,difficulty):
         prompt = f"Genarate 3 quizes based on the {difficulty}. Make sure to markdown to differentiate the options. Add correct answer after the quiz"

         response = client.models.generate_content(
         model="gemini-3-flash-preview",
         contents=[images, prompt]
        )
        
         return response.text



