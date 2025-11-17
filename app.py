import streamlit as st
import os
import logging
import time
import base64
from io import BytesIO
from dotenv import load_dotenv
import openai
from openai import OpenAI
import requests

# Page configuration MUST be the first Streamlit command
st.set_page_config(
    page_title="Voice to Image Generator",
    page_icon="🎨",
    layout="wide"
)

# Load environment variables
load_dotenv()

# Configure logging to console
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler()]
)
logger = logging.getLogger(__name__)

# Initialize OpenAI client
api_key = os.getenv("OPENAI_API_KEY")
client = None

if not api_key:
    logger.warning("OPENAI_API_KEY not found in environment variables")
    st.error("⚠️ Please set OPENAI_API_KEY in your .env file")
else:
    try:
        # Initialize client with explicit parameters to avoid proxy issues
        client = OpenAI(
            api_key=api_key,
            timeout=60.0,
            max_retries=2
        )
        logger.info("OpenAI client initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize OpenAI client: {str(e)}")
        st.error(f"❌ Failed to initialize OpenAI client: {str(e)}")

# Custom CSS for better UI
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .step-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2c3e50;
        margin-top: 1.5rem;
        margin-bottom: 0.5rem;
    }
    .info-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-header">🎨 Voice to Image Generator</h1>', unsafe_allow_html=True)
st.markdown("---")

# Initialize session state
if 'audio_file' not in st.session_state:
    st.session_state.audio_file = None
if 'transcript' not in st.session_state:
    st.session_state.transcript = None
if 'image_prompt' not in st.session_state:
    st.session_state.image_prompt = None
if 'generated_image' not in st.session_state:
    st.session_state.generated_image = None
if 'models_used' not in st.session_state:
    st.session_state.models_used = {
        'transcription': None,
        'llm': None,
        'image_generation': None
    }
if 'processing_steps' not in st.session_state:
    st.session_state.processing_steps = []

def log_step(step_name, message, data=None):
    """Log a processing step to both console and UI"""
    timestamp = time.strftime("%H:%M:%S")
    log_message = f"[{timestamp}] {step_name}: {message}"
    logger.info(log_message)
    
    if data:
        log_message += f" | Data: {data}"
    
    st.session_state.processing_steps.append(log_message)

def transcribe_audio(audio_bytes):
    """Convert voice recording to text using OpenAI Whisper"""
    if not client:
        raise ValueError("OpenAI client is not initialized. Please set OPENAI_API_KEY in your .env file")
    
    log_step("STEP 1", "Starting audio transcription")
    
    try:
        audio_file = BytesIO(audio_bytes)
        audio_file.name = "recording.wav"
        
        logger.info("Sending audio to OpenAI Whisper API")
        # API requires both file and model parameters
        transcript_response = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio_file
        )
        
        transcript = transcript_response.text
        st.session_state.models_used['transcription'] = "whisper-1"
        log_step("STEP 1", "Audio transcription completed", f"Transcript: {transcript}")
        
        return transcript
    except Exception as e:
        error_msg = str(e)
        logger.error(f"Error during transcription: {error_msg}")
        log_step("STEP 1", "ERROR - Audio transcription failed", error_msg)
        
        # Provide helpful error messages for common issues
        if "does not have access to model" in error_msg or "model_not_found" in error_msg:
            detailed_error = """
            **Model Access Error:** Your OpenAI project doesn't have access to Whisper-1.
            
            **To fix this:**
            1. Go to https://platform.openai.com/settings/organization
            2. Check your organization/project settings
            3. Enable Whisper API access in your project
            4. Or ensure your API key has the necessary permissions
            
            If you're using a team/organization account, contact your administrator to enable Whisper access.
            """
            st.error(detailed_error)
        elif "403" in error_msg or "Forbidden" in error_msg:
            st.error("**403 Forbidden:** Check that your API key has the correct permissions and that Whisper is enabled for your account.")
        
        raise

def convert_to_image_prompt(transcript):
    """Use LLM to convert transcript into an image generation prompt"""
    if not client:
        raise ValueError("OpenAI client is not initialized. Please set OPENAI_API_KEY in your .env file")
    
    log_step("STEP 2", "Converting transcript to image prompt")
    
    try:
        system_prompt = """You are a creative assistant that converts user requests into detailed image generation prompts.
        Convert the user's request into a clear, descriptive prompt suitable for DALL-E image generation.
        Include relevant details about style, mood, colors, composition, and any specific elements mentioned.
        Keep the prompt concise but descriptive (max 150 words)."""
        
        logger.info("Sending transcript to GPT-4 for prompt generation")
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Convert this request into an image generation prompt: {transcript}"}
            ],
            temperature=0.7,
            max_tokens=200
        )
        
        image_prompt = response.choices[0].message.content.strip()
        st.session_state.models_used['llm'] = "gpt-4"
        log_step("STEP 2", "Image prompt generated", f"Prompt: {image_prompt[:100]}...")
        
        return image_prompt
    except Exception as e:
        error_msg = f"Error during prompt generation: {str(e)}"
        logger.error(error_msg)
        log_step("STEP 2", "ERROR - Prompt generation failed", error_msg)
        raise

def generate_image(prompt):
    """Generate image using OpenAI image generation models"""
    if not client:
        raise ValueError("OpenAI client is not initialized. Please set OPENAI_API_KEY in your .env file")
    
    log_step("STEP 3", "Generating image")
    
    try:
        logger.info(f"Generating image with prompt: {prompt[:100]}...")
        
        # Try new gpt-image-1 model first (returns base64)
        try:
            response = client.images.generate(
                model="gpt-image-1",
                prompt=prompt,
                size="1024x1024",
                response_format="b64_json"
            )
            
            # Handle base64 response
            if hasattr(response.data[0], 'b64_json') and response.data[0].b64_json:
                image_base64 = response.data[0].b64_json
                image_bytes = base64.b64decode(image_base64)
                st.session_state.models_used['image_generation'] = "gpt-image-1"
                log_step("STEP 3", "Image generated successfully (base64)", "Using gpt-image-1 model")
                return image_bytes
            else:
                raise Exception("No b64_json in response")
                
        except Exception as model_error:
            error_str = str(model_error)
            logger.warning(f"gpt-image-1 failed: {error_str}, trying dall-e-3")
            
            # Fallback to DALL-E 3
            response = client.images.generate(
                model="dall-e-3",
                prompt=prompt,
                n=1,
                size="1024x1024",
                quality="standard"
            )
            
            # Handle URL response
            if hasattr(response.data[0], 'url') and response.data[0].url:
                image_url = response.data[0].url
                st.session_state.models_used['image_generation'] = "dall-e-3"
                log_step("STEP 3", "Image generated successfully (URL)", f"Image URL: {image_url[:50]}...")
                
                # Download the image from URL
                image_response = requests.get(image_url)
                image_bytes = image_response.content
                return image_bytes
            else:
                raise Exception("No URL or b64_json in response")
                
    except Exception as e:
        error_msg = f"Error during image generation: {str(e)}"
        logger.error(error_msg)
        log_step("STEP 3", "ERROR - Image generation failed", error_msg)
        
        # Provide helpful error messages
        if "does not have access to model" in error_msg or "model_not_found" in error_msg:
            st.error("**Model Access Error:** Your OpenAI project doesn't have access to image generation models. Please enable gpt-image-1 or dall-e-3 in your project settings.")
        elif "403" in error_msg or "Forbidden" in error_msg:
            st.error("**403 Forbidden:** Check that your API key has permissions for image generation models.")
        
        raise

# Sidebar for voice recording
with st.sidebar:
    st.markdown("### 🎤 Record Your Voice")
    st.markdown("Click the microphone button below to record your voice message.")
    st.markdown("*Make sure your browser has microphone permissions enabled.*")
    
    # Use Streamlit's native audio input for microphone recording
    audio_file = st.audio_input(
        label="🎙️ Click to start recording",
        help="Click to record from your microphone. Stop when finished speaking.",
        label_visibility="visible"
    )
    
    if audio_file:
        # Read the audio file to get bytes
        audio_bytes = audio_file.read()
        st.session_state.audio_file = audio_bytes
        st.audio(audio_file, format="audio/wav")
        
        if st.button("🎨 Generate Image", type="primary", use_container_width=True):
            try:
                # Reset previous results
                st.session_state.transcript = None
                st.session_state.image_prompt = None
                st.session_state.generated_image = None
                st.session_state.processing_steps = []
                
                with st.spinner("Processing your request..."):
                    # Step 1: Transcribe audio
                    transcript = transcribe_audio(audio_bytes)
                    st.session_state.transcript = transcript
                    
                    # Step 2: Convert to image prompt
                    image_prompt = convert_to_image_prompt(transcript)
                    st.session_state.image_prompt = image_prompt
                    
                    # Step 3: Generate image
                    image_bytes = generate_image(image_prompt)
                    st.session_state.generated_image = image_bytes
                    
                st.success("✅ Image generated successfully!")
                st.rerun()
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                logger.error(f"Application error: {str(e)}", exc_info=True)

# Main content area
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown('<div class="step-header">📝 Step 1: Audio Transcript</div>', unsafe_allow_html=True)
    if st.session_state.transcript:
        st.markdown('<div class="info-box">', unsafe_allow_html=True)
        st.write(st.session_state.transcript)
        st.markdown('</div>', unsafe_allow_html=True)
        log_step("UI", "Transcript displayed in UI")
    else:
        st.info("Record a voice message to see the transcript here")
    
    st.markdown('<div class="step-header">✨ Step 2: Image Generation Prompt</div>', unsafe_allow_html=True)
    if st.session_state.image_prompt:
        st.markdown('<div class="info-box">', unsafe_allow_html=True)
        st.write(st.session_state.image_prompt)
        st.markdown('</div>', unsafe_allow_html=True)
        log_step("UI", "Image prompt displayed in UI")
    else:
        st.info("The image generation prompt will appear here after processing")

with col2:
    st.markdown('<div class="step-header">🖼️ Step 3: Generated Image</div>', unsafe_allow_html=True)
    if st.session_state.generated_image:
        from PIL import Image
        image = Image.open(BytesIO(st.session_state.generated_image))
        st.image(image, use_container_width=True, caption="Generated Image")
        log_step("UI", "Generated image displayed in UI")
        
        # Download button
        st.download_button(
            label="📥 Download Image",
            data=st.session_state.generated_image,
            file_name="generated_image.png",
            mime="image/png"
        )
    else:
        st.info("Your generated image will appear here")

# Models used section
st.markdown("---")
st.markdown('<div class="step-header">🔧 Models & Services Used</div>', unsafe_allow_html=True)
models_col1, models_col2, models_col3 = st.columns(3)

with models_col1:
    st.metric(
        "Transcription Model",
        st.session_state.models_used['transcription'] or "Not used"
    )

with models_col2:
    st.metric(
        "LLM Model",
        st.session_state.models_used['llm'] or "Not used"
    )

with models_col3:
    st.metric(
        "Image Generation Model",
        st.session_state.models_used['image_generation'] or "Not used"
    )

# Processing steps / logs
if st.session_state.processing_steps:
    st.markdown("---")
    with st.expander("📋 View Processing Logs"):
        for step in st.session_state.processing_steps:
            st.text(step)

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #7f8c8d; padding: 1rem;'>
        <p>Voice to Image Generator | Powered by OpenAI Whisper, GPT-4, and DALL-E 3</p>
    </div>
""", unsafe_allow_html=True)


