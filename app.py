import streamlit as st
from api_calling import note_genarator,audio_transcription,quiz_generator
from PIL import Image
from gtts import gTTS
import io

st.title("Note Summary and Quiz Generator")
st.markdown("upload upto 3 images to generate Note summary and Quizes")

st.divider()

with st.sidebar:
    st.header("controls")

    
    images = st.file_uploader("Upload the photos of your note",type=['jpg','png','jpeg'], accept_multiple_files = True)
    pil_images = []
    
    for img in images:
     
     pil_img = Image.open(img)
     pil_images.append(pil_img)
            
    if pil_images:
        if len(pil_images) >3 :
            st.error("Upload at max 3 images")
        else:
            col = st.columns(len(pil_images))

            
            for i , img in enumerate(images):
                with col[i]:
                    st.image(img)

    #catagory niye

    selected_option = st.selectbox("Enter the Difficulty of your quiz",('Easy','Medium','Hard'),index=None
    )            
    pressed = st.button("Click The Button to initiate AI",type ="primary")
    if selected_option:
        st.markdown(selected_option)
    else:
        st.error("You must select one difficulty")
    

if pressed:
    if not images:
        st.error("You must upload 1 image")
    if not selected_option:
        st.error("You must select a dificulty level")
    
    if images and selected_option:
        # your note
        with st.container(border = True):
            st.subheader('Your Note')

            with st.spinner("AI is writing notes for you"):
              

              generated_notes =note_genarator(pil_images)
              st.markdown(generated_notes)

        with st.container(border =True):
            st.subheader("Audio Transcript")
            with st.spinner("Audio is being generated"):

              audio_transcript = audio_transcription(generated_notes)
              st.audio(audio_transcript)

        with st.container(border = True):
            st.subheader(f"Quiz: {selected_option}")
            with st.spinner("AI is generating the quizes"):

              quizes = quiz_generator(pil_images,selected_option)


              st.markdown(quizes)   


