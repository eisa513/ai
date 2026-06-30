import streamlit as st
import os
import requests
import json
import google.generativeai as genai
from openai import OpenAI
from PIL import Image
import io

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="OmniAI Hub - Ultimate AI Bot",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS ---
st.markdown("""
<style>
    .main-title {
        font-size: 42px;
        font-weight: bold;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 10px;
    }
    .sub-title {
        font-size: 18px;
        color: #6c757d;
        text-align: center;
        margin-bottom: 30px;
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        height: 45px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🚀 OmniAI Hub: The Ultimate Multi-Model Bot</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Power of ChatGPT, Gemini, Hailuo Video & Pro Graphics in One Place</div>', unsafe_allow_html=True)

# --- SIDEBAR: API CONFIGURATION ---
with st.sidebar:
    st.header("🔑 API Keys & Configuration")
    st.caption("Enter your API keys below to unlock unlimited direct access to the models.")
    
    openai_key = st.text_input("OpenAI API Key (ChatGPT / DALL-E)", type="password")
    gemini_key = st.text_input("Google Gemini API Key", type="password")
    hailuo_key = st.text_input("Hailuo / Minimax API Key (Video)", type="password")
    hf_key = st.text_input("HuggingFace Token (Free Image Models)", type="password")
    
    st.divider()
    st.subheader("💡 Tips for Unlimited Use")
    st.markdown("""
    - **ChatGPT / DALL-E:** Use OpenAI Pay-as-you-go keys.
    - **Gemini:** Get a free API key from Google AI Studio.
    - **Hailuo AI:** Minimax API key for ultra-realistic text-to-video.
    - **Free Backup:** HuggingFace token gives access to open-source image generation.
    """)

# --- NAVIGATION TABS ---
tab_chat, tab_image, tab_video = st.tabs(["💬 Ultimate Chat AI", "🎨 Image & Graphics Studio", "🎥 Hailuo Video Generator"])

# ==========================================
# TAB 1: ULTIMATE CHAT AI
# ==========================================
with tab_chat:
    st.subheader("💬 Multi-Model Text Assistant")
    
    col1, col2 = st.columns([1, 3])
    with col1:
        model_choice = st.selectbox(
            "Select Strong AI Model",
            ["Google Gemini (1.5 Pro)", "OpenAI (GPT-4o)", "Arena Mode (Compare Both)"]
        )
        temperature = st.slider("Creativity (Temperature)", 0.0, 1.0, 0.7)
        
    with col2:
        if "chat_history" not in st.session_state:
            st.session_state.chat_history = []
            
        # Display Chat
        for message in st.session_state.chat_history:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
                
        user_prompt = st.chat_input("Ask anything... (e.g. Write a script, analyze data, write code)")
        
        if user_prompt:
            # Append user message
            st.session_state.chat_history.append({"role": "user", "content": user_prompt})
            with st.chat_message("user"):
                st.markdown(user_prompt)
                
            with st.chat_message("assistant"):
                with st.spinner(f"Thinking using {model_choice}..."):
                    try:
                        if model_choice == "Google Gemini (1.5 Pro)":
                            if not gemini_key:
                                st.warning("Please enter your Google Gemini API key in the sidebar.")
                            else:
                                genai.configure(api_key=gemini_key)
                                model = genai.GenerativeModel("gemini-1.5-pro")
                                response = model.generate_content(user_prompt, generation_config={"temperature": temperature})
                                st.markdown(response.text)
                                st.session_state.chat_history.append({"role": "assistant", "content": response.text})
                                
                        elif model_choice == "OpenAI (GPT-4o)":
                            if not openai_key:
                                st.warning("Please enter your OpenAI API key in the sidebar.")
                            else:
                                client = OpenAI(api_key=openai_key)
                                response = client.chat.completions.create(
                                    model="gpt-4o",
                                    messages=[{"role": "user", "content": user_prompt}],
                                    temperature=temperature
                                )
                                reply = response.choices[0].message.content
                                st.markdown(reply)
                                st.session_state.chat_history.append({"role": "assistant", "content": reply})

                        elif model_choice == "Arena Mode (Compare Both)":
                            if not openai_key or not gemini_key:
                                st.warning("Please enter BOTH OpenAI and Gemini API keys in the sidebar for Arena Mode.")
                            else:
                                col_a, col_b = st.columns(2)
                                with col_a:
                                    st.markdown("### 🟢 Gemini 1.5 Pro Response")
                                    genai.configure(api_key=gemini_key)
                                    g_model = genai.GenerativeModel("gemini-1.5-pro")
                                    g_res = g_model.generate_content(user_prompt)
                                    st.markdown(g_res.text)
                                    
                                with col_b:
                                    st.markdown("### 🔵 GPT-4o Response")
                                    client = OpenAI(api_key=openai_key)
                                    o_res = client.chat.completions.create(model="gpt-4o", messages=[{"role": "user", "content": user_prompt}])
                                    st.markdown(o_res.choices[0].message.content)
                                    
                                st.session_state.chat_history.append({"role": "assistant", "content": f"**Arena Comparison generated for:** {user_prompt}"})

                    except Exception as e:
                        st.error(f"Error generating response: {str(e)}")

# ==========================================
# TAB 2: IMAGE & GRAPHICS STUDIO
# ==========================================
with tab_image:
    st.subheader("🎨 AI Image & Graphics Generator")
    st.caption("Create stunning high-quality graphics, thumbnails, logos, and realistic images.")
    
    img_col1, img_col2 = st.columns([1, 2])
    
    with img_col1:
        img_model = st.selectbox("Select Image Engine", ["DALL-E 3 (OpenAI)", "Stable Diffusion XL (Free via HuggingFace)"])
        aspect_ratio = st.selectbox("Aspect Ratio", ["1:1 (Square)", "16:9 (Landscape)", "9:16 (Portrait)"])
        image_prompt = st.text_area("Describe the graphic/image you want to generate:", placeholder="A futuristic cyberpunk city with neon glowing signs, 4k render, Unreal Engine 5...")
        generate_img_btn = st.button("🎨 Generate Image")
        
    with img_col2:
        if generate_img_btn and image_prompt:
            with st.spinner("Generating beautiful artwork..."):
                try:
                    if img_model == "DALL-E 3 (OpenAI)":
                        if not openai_key:
                            st.warning("Please enter your OpenAI API key in the sidebar to use DALL-E 3.")
                        else:
                            size = "1024x1024" if aspect_ratio == "1:1 (Square)" else ("1792x1024" if aspect_ratio == "16:9 (Landscape)" else "1024x1792")
                            client = OpenAI(api_key=openai_key)
                            response = client.images.generate(
                                model="dall-e-3",
                                prompt=image_prompt,
                                size=size,
                                quality="standard",
                                n=1,
                            )
                            image_url = response.data[0].url
                            st.image(image_url, caption=image_prompt, use_column_width=True)
                            
                    elif img_model == "Stable Diffusion XL (Free via HuggingFace)":
                        if not hf_key:
                            st.warning("Please enter your HuggingFace Token in the sidebar. (Get it free at huggingface.co)")
                        else:
                            API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"
                            headers = {"Authorization": f"Bearer {hf_key}"}
                            response = requests.post(API_URL, headers=headers, json={"inputs": image_prompt})
                            if response.status_code == 200:
                                image = Image.open(io.BytesIO(response.content))
                                st.image(image, caption=image_prompt, use_column_width=True)
                            else:
                                st.error(f"Error from HuggingFace API: {response.text}")
                except Exception as e:
                    st.error(f"Failed to generate image: {str(e)}")

# ==========================================
# TAB 3: HAILUO VIDEO GENERATOR
# ==========================================
with tab_video:
    st.subheader("🎥 Hailuo AI / Minimax Video Generator")
    st.caption("Convert your text prompts into highly realistic AI videos using Hailuo/Minimax cutting-edge models.")
    
    vid_col1, vid_col2 = st.columns([1, 2])
    
    with vid_col1:
        video_prompt = st.text_area("Video Prompt:", placeholder="A cinematic drone shot of a snowy mountain during golden hour, 4k, photorealistic...")
        generate_vid_btn = st.button("🎥 Generate Video")
        st.markdown("""
        **How Hailuo AI integration works:**
        This connects directly to the Minimax Hailuo Video API. Once submitted, the video rendering takes 2-5 minutes depending on queue times.
        """)

    with vid_col2:
        if generate_vid_btn and video_prompt:
            if not hailuo_key:
                st.warning("Please enter your Hailuo / Minimax API key in the sidebar.")
                st.info("If you don't have a direct Hailuo API key, you can also use Replicate API keys for video generation models (like Runway/Luma).")
            else:
                with st.spinner("Initializing Hailuo Video Generation... (This may take a few minutes)"):
                    try:
                        # Minimax Hailuo API calling structure
                        url = "https://api.minimax.chat/v1/video_generation"
                        headers = {
                            "authorization": f"Bearer {hailuo_key}",
                            "content-type": "application/json",
                        }
                        payload = {
                            "model": "video-01",
                            "prompt": video_prompt
                        }
                        # Make initial request to start job
                        response = requests.post(url, headers=headers, json=payload)
                        if response.status_code == 200:
                            data = response.json()
                            task_id = data.get("task_id")
                            st.success(f"Video task queued successfully! Task ID: {task_id}")
                            st.info("The video is rendering on Hailuo servers. In a fully deployed production app, a webhook will stream the MP4 file right here once complete.")
                        else:
                            st.error(f"API Error: {response.text}")
                            
                    except Exception as e:
                        st.error(f"Failed to request video: {str(e)}")
