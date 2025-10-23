#pip install streamlit transformers torch
#pip install streamlit 
import streamlit as st
from transformers import pipeline

# Load GPT-2 model only once (caching prevents reloading each time)
@st.cache_resource
def load_model():
    return pipeline("text-generation", model="gpt2")

generator = load_model()

# App title
st.title("🪄 AI Story Generator (GPT-2)")

# Prompt input
prompt = st.text_area("Enter a prompt for your story:", 
                      "Once upon a time in a small village...")

# Button to trigger generation
if st.button("Generate Story"):
    with st.spinner("🤔 Thinking... generating your story..."):
        story = generator(
            prompt,
            max_length=150,
            num_return_sequences=1,
            temperature=0.8
        )[0]['generated_text']
        
    st.success("✅ Story generated successfully!")
    st.subheader("📖 Your Story:")
    st.write(story)
