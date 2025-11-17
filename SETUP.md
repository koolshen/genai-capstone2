# Quick Setup Guide

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Create .env File

Create a file named `.env` in the root directory with your OpenAI API key:

```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

You can get your API key from: https://platform.openai.com/api-keys

## Step 3: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser automatically.

## Step 4: Test the Application

1. Click the microphone icon in the sidebar
2. Record a voice message (e.g., "A beautiful sunset over the ocean")
3. Click "Generate Image"
4. Wait for the processing to complete
5. View your generated image!

## Notes

- Make sure your browser has microphone permissions enabled
- The first run may take a moment to load all dependencies
- Check the console/terminal for processing logs
- Ensure you have sufficient OpenAI API credits


