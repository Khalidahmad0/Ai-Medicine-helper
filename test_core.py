import streamlit as st
import ollama
from PIL import Image
import base64
import io


st.set_page_config(
    page_title="Clarity App",
    page_icon="�",
    layout="centered", 
)


st.title("Clarity 💊")
st.markdown("Medication safety in your palm. Upload a photo of a medication bottle, and let AI read the instructions for you.")


uploaded_file = st.file_uploader("Choose an image of a medication bottle...", type=["jpg", "jpeg", "png"])

def image_to_base64(image):
    """Converts a PIL Image object to a base64 encoded string."""
    # Create a buffer to hold the image data in memory
    buffered = io.BytesIO()
    # Save the image to the buffer in PNG format
    image.save(buffered, format="PNG")
    # Encode the bytes from the buffer to a base64 string
    return base64.b64encode(buffered.getvalue()).decode('utf-8')


if uploaded_file is not None:
    
    image = Image.open(uploaded_file)
    
   
    st.image(image, caption='Uploaded Image.', use_column_width=True)
    
   
    with st.spinner('Clarity AI is reading the label...'):
        try:
            
            b64_image = image_to_base64(image)

           
            client = ollama.Client(host='http://127.0.0.1:11434')

            
            response = client.chat(
                model='llava',
                messages=[
                    {
                        'role': 'user',
                        'content': 'This is a photo of a medication bottle. Please extract only the drug name, dosage, and instructions. Be very clear and concise. Format the output with clear headings for "Drug Name", "Dosage", and "Instructions".',
                        'images': [b64_image]
                    }
                ]
            )
            
            
            st.success('Done! Here are the details:')
            st.markdown(response['message']['content'])

        except Exception as e:
            
            st.error(f"An error occurred. Please ensure Ollama is running.")
            st.error(f"Error details: {e}")


st.markdown("---")
st.markdown("Built for the **Gemma 3n**")

