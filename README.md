# 🎨 Voice to Image Generator

A Streamlit application that converts voice messages into AI-generated images using OpenAI's Whisper, GPT-4, and DALL-E 3 models.

## Features

- 🎤 **Voice Recording**: Record short voice messages directly in the browser
- 📝 **Automatic Transcription**: Converts speech to text using OpenAI Whisper
- 🤖 **Intelligent Prompt Generation**: Uses GPT-4 to create detailed image generation prompts
- 🖼️ **Image Generation**: Creates images using DALL-E 3 based on your voice request
- 📊 **Transparent Workflow**: View all intermediate data including transcripts, prompts, and models used
- 📋 **Processing Logs**: Real-time console and UI logs of all processing steps

## Prerequisites

- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

## Installation

1. **Clone the repository** (or navigate to the project directory)

```bash
cd GenerativeAi2
```

2. **Create a virtual environment** (recommended)

```bash
python -m venv venv
```

3. **Activate the virtual environment**

- On Windows:
```bash
venv\Scripts\activate
```

- On macOS/Linux:
```bash
source venv/bin/activate
```

4. **Install dependencies**

```bash
pip install -r requirements.txt
```

5. **Set up environment variables**

Create a `.env` file in the root directory:

```bash
OPENAI_API_KEY=your_openai_api_key_here
```

Or copy the example file:

```bash
copy .env.example .env
```

Then edit `.env` and add your OpenAI API key.

## Usage

### Quick Start

1. **Start the Streamlit application**

Open a terminal/command prompt in the project directory and run:

```bash
streamlit run app.py
```

2. **Open your browser**

The app will automatically open in your default browser, typically at `http://localhost:8501`

If it doesn't open automatically, navigate to: `http://localhost:8501`

3. **Grant microphone permissions**

When you first use the app, your browser will ask for microphone permissions. Click **"Allow"** to enable voice recording.

## Step-by-Step Instructions

### Step 1: Record Your Voice Message

1. **Locate the microphone button** in the left sidebar
2. **Click the microphone icon** (🎙️) that says "Click to start recording"
3. **Speak your image request** clearly into your microphone
   
   Example requests:
   - "A serene sunset over mountains with purple clouds"
   - "A futuristic city at night with neon lights"
   - "A cozy cabin in the woods covered in snow"
   - "A magical forest with glowing mushrooms"

4. **Stop recording** when finished (the recording will stop automatically, or click to stop)
5. **Review your recording** - you'll hear a playback of your voice message
6. **Click the "🎨 Generate Image" button** to process your request

### Step 2: View Transcription Results

After clicking "Generate Image", the app will:

1. **Transcribe your audio** using OpenAI Whisper-1
   - Your spoken words appear in the "📝 Step 1: Audio Transcript" section
   - You can verify the transcription accuracy

### Step 3: Review the Image Generation Prompt

The app automatically:

1. **Converts your transcript** to an optimized image generation prompt using GPT-4
2. **Displays the generated prompt** in the "✨ Step 2: Image Generation Prompt" section
   - This prompt is optimized for best image generation results
   - You can see exactly what description will be sent to the image generator

### Step 4: View Your Generated Image

The final step:

1. **Image generation** happens automatically using DALL-E 3 or gpt-image-1
2. **Your generated image** appears in the "🖼️ Step 3: Generated Image" section
3. **Download the image** using the "📥 Download Image" button (optional)

### Step 5: Review Processing Information

At the bottom of the app, you can see:

- **Models Used**: Lists which models were used for transcription, prompt generation, and image creation
- **Processing Logs**: Click "📋 View Processing Logs" to see detailed timestamps and processing steps

## Complete Workflow Example

Here's a complete example of using the app from start to finish:

**User Action**: Click microphone → Record: "A beautiful sunset over the ocean with dolphins jumping"

**App Processing**:
1. ✅ Audio recorded and saved
2. ✅ Transcription: "A beautiful sunset over the ocean with dolphins jumping"
3. ✅ Image Prompt Generated: "A stunning cinematic sunset over a serene ocean, with dolphins gracefully leaping from the water, vibrant orange and pink sky reflecting on the calm waves, professional photography style"
4. ✅ Image Generated: Beautiful AI-created image matching the description

**User Result**: Downloads the generated image

## Visual Workflow Guide (with Screenshots)

### Screenshot 1: Application Interface
![Application Interface](screenshots/result.png)
*The main application interface showing the voice recording sidebar and results area*

### Step 1: Record Voice Message
1. Click the microphone button in the sidebar (left side)
2. Grant microphone permissions when prompted by your browser
3. Speak your image request clearly
4. Stop recording when finished

**What happens**: Your voice is recorded and displayed as an audio player

### Step 2: Generate Image
1. Click the **"🎨 Generate Image"** button
2. Wait for processing (you'll see a spinner)

**What happens behind the scenes**:
- Your audio is sent to OpenAI Whisper for transcription
- The transcript is sent to GPT-4 to create an optimized image prompt
- The prompt is sent to DALL-E 3 or gpt-image-1 for image generation

### Step 3: View Results
The results are displayed in three sections:

1. **Audio Transcript** (Left column)
   - Shows exactly what you said
   - Transcription from OpenAI Whisper

2. **Image Generation Prompt** (Left column)
   - Shows the AI-optimized prompt
   - Created by GPT-4 based on your voice message

3. **Generated Image** (Right column)
   - The final AI-generated image
   - Created by DALL-E 3 or gpt-image-1
   - Downloadable with one click

### Step 4: Review Models & Logs
Scroll down to see:
- **Models Used**: Which AI models processed your request
- **Processing Logs**: Detailed step-by-step logs with timestamps

**Example Output**:
```
Models Used:
- Transcription Model: whisper-1
- LLM Model: gpt-4
- Image Generation Model: dall-e-3

Processing Logs:
[14:30:15] STEP 1: Starting audio transcription
[14:30:16] STEP 1: Audio transcription completed | Transcript: A beautiful sunset...
[14:30:17] STEP 2: Converting transcript to image prompt
[14:30:18] STEP 2: Image prompt generated
[14:30:19] STEP 3: Generating image with DALL-E
[14:30:25] STEP 3: Image generated successfully
```

## Application Architecture

```
User Voice Input (Browser Microphone)
    ↓
Streamlit Audio Input (Captures audio)
    ↓
OpenAI Whisper-1 (Speech-to-Text)
    ↓ Transcript: "A beautiful sunset over mountains"
    ↓
GPT-4 (Converts to Image Prompt)
    ↓ Optimized Prompt: "A stunning cinematic sunset over majestic 
    ↓ snow-capped mountains, vibrant orange and pink sky, 
    ↓ professional photography, 4K quality"
    ↓
DALL-E 3 / gpt-image-1 (Image Generation)
    ↓ AI-Generated Image (1024x1024)
    ↓
Display in Streamlit UI
    - Show transcript
    - Show prompt
    - Display image
    - Download option
```

## Model Information

The application uses the following AI models:

1. **OpenAI Whisper-1** (Audio Transcription)
   - Converts speech to text
   - Highly accurate for multiple languages
   - Cost: ~$0.006 per minute

2. **GPT-4** (Prompt Optimization)
   - Converts natural language to optimized image generation prompts
   - Adds artistic details, style, and composition guidance
   - Cost: ~$0.03-0.06 per request

3. **DALL-E 3 or gpt-image-1** (Image Generation)
   - Creates high-quality images from text descriptions
   - DALL-E 3: Returns image URL
   - gpt-image-1: Returns base64-encoded image (faster)
   - Cost: ~$0.040 per image (1024x1024)

## Project Structure

```
GenerativeAi2/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .gitignore           # Git ignore file
├── README.md            # This file
└── screenshots/         # Screenshot examples (create this folder)
```

## Console Logging

All processing steps are logged to the console with timestamps:
- Audio transcription start/completion
- LLM prompt generation
- Image generation requests
- Error messages (if any)

Example console output:
```
2024-01-15 10:30:15 - __main__ - INFO - [10:30:15] STEP 1: Starting audio transcription
2024-01-15 10:30:16 - __main__ - INFO - [10:30:16] STEP 1: Audio transcription completed | Data: Transcript: A beautiful sunset...
2024-01-15 10:30:17 - __main__ - INFO - [10:30:17] STEP 2: Converting transcript to image prompt
```

## Troubleshooting

### Issue: "OPENAI_API_KEY not found"
**Symptoms**: Error message appears in red at the top of the app

**Solution**: 
1. Make sure you have created a `.env` file in the project root directory
2. Add your API key: `OPENAI_API_KEY=sk-your-key-here`
3. Restart the Streamlit app

### Issue: Audio recording not working
**Symptoms**: Microphone button doesn't respond or browser shows permission error

**Solution**: 
1. Click the browser's permission prompt to allow microphone access
2. Check browser settings: Chrome → Settings → Privacy and Security → Site Settings → Microphone
3. Ensure your microphone is connected and working (test in other applications)
4. Try refreshing the page

### Issue: "Model not found" or "403 Forbidden" errors
**Symptoms**: Error about model access or permissions

**Solution**:
1. Go to https://platform.openai.com/settings/organization
2. Check that Whisper-1, GPT-4, and DALL-E 3 (or gpt-image-1) are enabled for your project
3. Ensure your API key has the necessary permissions
4. If using an organization account, contact your administrator

### Issue: Image generation fails
**Symptoms**: Error during image generation step

**Solutions**:
1. Check your OpenAI API key has sufficient credits
2. Verify DALL-E 3 or gpt-image-1 access is enabled in your project
3. Check your API usage limits at https://platform.openai.com/usage
4. Ensure you have available credits

### Issue: Module not found errors
**Symptoms**: ImportError or ModuleNotFoundError when starting the app

**Solution**: 
1. Make sure all dependencies are installed: `pip install -r requirements.txt`
2. If using a virtual environment, ensure it's activated
3. Try upgrading packages: `pip install --upgrade -r requirements.txt`

### Issue: "streamlit has no attribute 'audio_input'"
**Symptoms**: AttributeError about audio_input

**Solution**: 
1. Upgrade Streamlit: `pip install --upgrade streamlit>=1.33.0`
2. Restart the Streamlit application

### Issue: App runs but shows errors in console
**Symptoms**: App loads but errors appear in terminal/console

**Solution**: 
1. Check the console output for specific error messages
2. Verify your `.env` file has the correct API key
3. Check internet connection
4. Review the troubleshooting section above for specific error types

## Tips for Best Results

1. **Speak clearly and at a moderate pace** - This improves transcription accuracy
2. **Be descriptive** - Include details like colors, mood, style, and composition for better image results
3. **Keep recordings under 30 seconds** - Shorter audio clips process faster and are more accurate
4. **Check your transcript** - Review the transcription before generating to ensure accuracy
5. **Experiment with descriptions** - Try different styles: "photorealistic", "digital art", "oil painting", etc.

## API Costs

This application uses OpenAI's API services:
- **Whisper-1**: $0.006 per minute of audio
- **GPT-4**: ~$0.03-0.06 per request (depending on prompt length)
- **DALL-E 3**: $0.040 per image (1024x1024)

*Prices as of 2024, check OpenAI's pricing page for current rates*

## License

This project is provided as-is for educational and demonstration purposes.

## Support

For issues or questions, please check:
- OpenAI API Documentation: https://platform.openai.com/docs
- Streamlit Documentation: https://docs.streamlit.io

---

**Note**: This application requires an active internet connection and valid OpenAI API credentials to function.


