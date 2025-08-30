def preprocess_text(text):
    # Function to preprocess the input text
    # This can include tasks like removing special characters, lowercasing, etc.
    cleaned_text = text.strip().lower()
    return cleaned_text

def save_audio(output_path, audio_data):
    # Function to save the generated audio to a file
    with open(output_path, 'wb') as audio_file:
        audio_file.write(audio_data)

def load_audio(input_path):
    # Function to load audio from a file
    with open(input_path, 'rb') as audio_file:
        audio_data = audio_file.read()
    return audio_data