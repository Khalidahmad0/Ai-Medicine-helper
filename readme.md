Clarity 💊 - Medication Safety in Your Palm
Clarity is a proof-of-concept application built for the Gemma 3n: Build for Impact hackathon. It's designed to prevent medication errors and empower users, especially seniors and those with visual impairments, to manage their health with confidence.

The Problem
Medication labels often have tiny, hard-to-read print. This can lead to dangerous mistakes in dosage and frequency, causing serious health consequences. For millions of people, a simple act of taking medicine is filled with anxiety and risk.

The Solution
Clarity uses the power of on-device, multimodal AI to solve this problem. Users simply point their phone's camera at any medication bottle, and the app instantly reads the critical information aloud in a clear voice.

Key Features:

Instant Recognition: Uses the llava vision model to extract the drug name, dosage, and instructions from an image.

Privacy-First: All processing happens 100% on the user's device via Ollama. No sensitive health data is ever sent to the cloud.

Offline Ready: Works reliably without an internet connection, ensuring it's always available when needed.

Technology Stack
AI Model: llava (via Ollama) for local, on-device image-to-text extraction.

Backend: Python

Frontend: Streamlit (for a simple, fast web interface)

AI Library: ollama-python

🚀 Local Setup and Running Instructions
Follow these steps to run the project on your local machine.

1. Prerequisites:

Python 3.8+ installed.

Ollama installed and running on your machine.

2. Clone the Repository:

git clone [YOUR_GITHUB_REPOSITORY_URL]
cd [YOUR_PROJECT_FOLDER]

3. Install Dependencies:
Create a file named requirements.txt and add the following lines:

streamlit
ollama
Pillow

Then, run this command in your terminal:

pip install -r requirements.txt

4. Download the AI Model:
Open your terminal and pull the llava model. This is a one-time download.

ollama pull llava

5. Run the Application:
Once the setup is complete, run the main application file (app.py):

streamlit run app.py

Troubleshooting:
If the command above gives a 'streamlit' is not recognized error, use this command instead:

python -m streamlit run app.py

This will open the Clarity app in your web browser.