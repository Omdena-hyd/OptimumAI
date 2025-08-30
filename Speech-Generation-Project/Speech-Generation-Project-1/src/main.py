from models.huggingface_model import load_model, generate_audio
from utils.helpers import preprocess_text

def main():
    # Load the Hugging Face text-to-audio model
    model = load_model()

    # Example text input
    text_input = "Hello, welcome to the Speech Generation Project!"

    # Preprocess the text input
    processed_text = preprocess_text(text_input)

    # Generate audio from the processed text
    audio_output = generate_audio(model, processed_text)

    # Save or play the audio output as needed
    # For example, you could save it to a file or play it directly

if __name__ == "__main__":
    main()