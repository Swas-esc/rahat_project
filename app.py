import streamlit as st
from audio_recorder_streamlit import audio_recorder
import data_repo
import voice_service
import logic

# --- 1. CONFIGURATION ---
st.set_page_config(
    page_title="RAHAT",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Inject PWA Logic
logic.inject_pwa_code()

# --- SESSION STATE ---
if "language" not in st.session_state:
    st.session_state.language = "en"
if "theme" not in st.session_state:
    st.session_state.theme = "dark"
if "nav_selection" not in st.session_state:
    st.session_state.nav_selection = "home"
if "navigate_to" not in st.session_state:
    st.session_state.navigate_to = None


# --- 2. THEME ENGINE & CSS ---
def inject_theme(theme_mode):
    if theme_mode == "light":
        bg_color = "#f4f4f5"  # Soft Gray-White
        sb_bg = "#ffffff"  # White Sidebar
        card_bg = "#ffffff"  # White Cards
        text_color = "#1f2937"  # Dark Text
        sub_text = "#6b7280"
        border_color = "#e5e7eb"
        shadow = "0 2px 4px rgba(0,0,0,0.05)"
        brand_color = "#e11d48"
        btn_hover_bg = "#f3f4f6"
    else:
        bg_color = "#0f172a"  # Dark Slate
        sb_bg = "#1e293b"  # Darker Sidebar
        card_bg = "#1e293b"  # Dark Cards
        text_color = "#f3f4f6"  # White Text
        sub_text = "#94a3b8"
        border_color = "#334155"
        shadow = "0 4px 6px rgba(0,0,0,0.3)"
        brand_color = "#fb7185"
        btn_hover_bg = "#334155"

    st.markdown(
        f"""
        <style>
        :root {{
            --bg-color: {bg_color};
            --sb-bg: {sb_bg};
            --card-bg: {card_bg};
            --text-color: {text_color};
            --sub-text: {sub_text};
            --border-color: {border_color};
            --shadow: {shadow};
            --brand-color: {brand_color};
            --btn-hover-bg: {btn_hover_bg};
        }}

        .stApp {{
            background-color: var(--bg-color);
            color: var(--text-color);
        }}

        h1, h2, h3, h4, p, label, li, .stMarkdown, .stRadio label {{
            color: var(--text-color) !important;
        }}

        /* --- SIDEBAR FIX --- */
        section[data-testid="stSidebar"] {{
            background-color: var(--sb-bg) !important;
            border-right: 1px solid var(--border-color);
        }}
        section[data-testid="stSidebar"] h1 {{
            font-size: 3rem !important;
            font-weight: 800 !important;
            color: var(--brand-color) !important;
            text-align: center;
        }}
        section[data-testid="stSidebar"] p {{
            color: var(--sub-text) !important;
        }}

        /* --- HOME PAGE BUTTONS --- */
        div[data-testid="column"] .stButton button {{
            height: 200px;
            width: 100%;
            background: linear-gradient(135deg, #10b981 0%, #059669 100%) !important;
            color: white !important;
            border: none !important;
            border-radius: 15px;
            box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3);
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            white-space: pre-wrap; 
            transition: transform 0.2s, box-shadow 0.2s;
        }}
        div[data-testid="column"] .stButton button:hover {{
            transform: translateY(-4px);
            box-shadow: 0 6px 20px rgba(16, 185, 129, 0.4);
        }}
        /* Force text inside buttons to be white */
        div[data-testid="column"] .stButton button p,
        div[data-testid="column"] .stButton button span,
        div[data-testid="column"] .stButton button div {{
            font-size: 1.1rem !important;
            font-weight: 600 !important;
            color: white !important;
        }}

        /* --- COMPLETE AUDIO RECORDER BLACK BOX REMOVAL --- */
        /* Target the iframe directly */
        iframe[title="audio_recorder_streamlit.audio_recorder"] {{
            background-color: transparent !important;
            background: transparent !important;
            border: none !important;
            box-shadow: none !important;
        }}
        
        /* Target all parent containers of the audio recorder */
        [data-testid="stVerticalBlock"]:has(iframe[title="audio_recorder_streamlit.audio_recorder"]),
        [data-testid="stVerticalBlock"]:has(iframe[title="audio_recorder_streamlit.audio_recorder"]) > div,
        .stElementContainer:has(iframe[title="audio_recorder_streamlit.audio_recorder"]),
        .stElementContainer:has(iframe[title="audio_recorder_streamlit.audio_recorder"]) > div,
        .element-container:has(iframe[title="audio_recorder_streamlit.audio_recorder"]),
        div:has(> iframe[title="audio_recorder_streamlit.audio_recorder"]) {{
            background-color: transparent !important;
            background: transparent !important;
            border: none !important;
            box-shadow: none !important;
            padding: 0 !important;
        }}
        
        /* Force transparency on the component wrapper */
        [data-testid="stVerticalBlock"] > div > div:has(iframe[title="audio_recorder_streamlit.audio_recorder"]) {{
            background: transparent !important;
            border: none !important;
        }}
        
        /* Remove black background from specific element containers */
        .element-container {{
            background: transparent !important;
        }}
        
        /* Hide any markdown headers and containers outside the feature card */
        section[data-testid="stVerticalBlock"] > div[data-testid="stVerticalBlock"] > div[data-testid="stMarkdownContainer"] {{
            display: none !important;
        }}
        
        /* Hide all standalone markdown h2 elements outside feature cards */
        [data-testid="column"] > [data-testid="stVerticalBlock"] > div > [data-testid="stMarkdownContainer"]:first-child {{
            display: none !important;
        }}
        
        /* Specifically target Voice Assistant heading outside card */
        [data-testid="column"] h2:not(.voice-instructions h2):not(.feature-card h2) {{
            display: none !important;
        }}
        
        /* Hide all markdown elements that appear before the feature card */
        .stMarkdown:has(+ .stMarkdown .feature-card) {{
            display: none !important;
        }}
        
        /* Target and hide stray headers in voice assistant section */
        section[data-testid="stVerticalBlock"] h2:not(.feature-card h2) {{
            display: none !important;
        }}
        
        /* Hide the expander box that appears above audio recorder */
        [data-testid="stExpander"]:has(iframe[title="audio_recorder_streamlit.audio_recorder"]) {{
            display: none !important;
        }}
        
        /* Hide any stale expander elements */
        .streamlit-expanderHeader {{
            display: none !important;
        }}
        
        /* Aggressively hide all empty or placeholder boxes */
        [data-testid="stVerticalBlock"] > div > div:empty,
        [data-testid="stHorizontalBlock"] > div > div:empty {{
            display: none !important;
        }}
        
        /* Voice recorder container styling */
        .voice-recorder-container {{
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 2rem;
            gap: 1.5rem;
        }}
        
        .voice-instructions {{
            text-align: center;
            max-width: 600px;
        }}
        
        .voice-instructions h3 {{
            color: var(--text-color);
            font-size: 1.8rem;
            margin-bottom: 1.5rem;
            font-weight: 600;
        }}
        
        .voice-instructions p {{
            color: var(--sub-text);
            font-size: 1rem;
            line-height: 1.6;
            margin-bottom: 1rem;
        }}
        
        .voice-steps {{
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 1rem;
            flex-wrap: wrap;
            margin: 1.5rem 0;
        }}
        
        .voice-step {{
            display: inline-block;
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: white;
            padding: 12px 20px;
            border-radius: 10px;
            font-weight: 600;
            font-size: 0.95rem;
            box-shadow: 0 2px 8px rgba(16, 185, 129, 0.3);
        }}
        
        .recorder-wrapper {{
            display: flex;
            justify-content: center;
            align-items: center;
            margin-top: 2rem;
            width: 100%;
        }}

        /* --- GENERAL CARDS --- */
        .feature-card {{
            background-color: var(--card-bg);
            padding: 2rem;
            border-radius: 15px;
            border: 1px solid var(--border-color);
            box-shadow: var(--shadow);
            text-align: center;
            margin-bottom: 1rem;
        }}
        
        /* --- ASHA WORKER CARDS --- */
        .asha-card {{
            background-color: var(--card-bg);
            padding: 1.5rem;
            border-radius: 12px;
            border: 1px solid var(--border-color);
            box-shadow: var(--shadow);
            margin-bottom: 1rem;
        }}
        .asha-card h3, .asha-card p {{
            color: var(--text-color) !important;
        }}

        /* --- INPUT FIELDS --- */
        .stTextInput input {{
            background-color: var(--card-bg) !important;
            color: var(--text-color) !important;
            border: 1px solid var(--border-color);
        }}
        
        /* --- CALL BUTTON --- */
        .call-btn {{
            display: block;
            background-color: #10b981;
            color: white !important;
            padding: 12px;
            border-radius: 8px;
            text-decoration: none !important;
            font-weight: bold;
            text-align: center;
            width: 100%;
            margin-top: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.2);
        }}
        .call-btn:hover {{ 
            opacity: 0.9; 
            text-decoration: none !important;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


inject_theme(st.session_state.theme)


# Helper for translations
def t(key):
    """Safely retrieve translation with error handling"""
    lang = st.session_state.language
    try:
        data = data_repo.get_translations()[lang]
        keys = key.split(".")
        val = data
        for k in keys:
            if isinstance(val, dict) and k in val:
                val = val[k]
            else:
                return key
        return val
    except (KeyError, TypeError, AttributeError):
        return key


# --- 3. SIDEBAR ---
with st.sidebar:
    st.title(t("app_name"))
    st.caption(t("tagline"))
    st.markdown("---")

    # Language
    lang_option = st.selectbox(
        "Language / भाषा",
        options=["en", "hi"],
        format_func=lambda x: "English" if x == "en" else "हिंदी",
        index=0 if st.session_state.language == "en" else 1,
    )
    if lang_option != st.session_state.language:
        st.session_state.language = lang_option
        st.rerun()

    st.markdown("---")

    # Navigation Logic
    NAV_OPTIONS = {
        "home": "Home" if st.session_state.language == "en" else "होम",
        "symptom_checker": t("menu.symptom_checker"),
        "asha_workers": t("menu.asha_workers"),
        "voice_assistant": t("menu.voice_assistant"),
    }

    # Handle navigation from home page buttons
    if st.session_state.navigate_to:
        st.session_state.nav_selection = st.session_state.navigate_to
        st.session_state.navigate_to = None

    selection = st.radio(
        "Menu",
        list(NAV_OPTIONS.keys()),
        format_func=lambda x: NAV_OPTIONS[x],
        key="nav_selection",
    )

# --- 4. PAGE LOGIC ---

# --- HOME PAGE ---
if selection == "home":
    welcome_text = (
        f"Welcome to {t('app_name')}"
        if st.session_state.language == "en"
        else f"{t('app_name')} में आपका स्वागत है"
    )

    st.markdown(
        f"""
        <div style="background: linear-gradient(90deg, #10b981 0%, #059669 100%); padding: 3rem; border-radius: 12px; color: white; margin-bottom: 2rem; text-align: center; box-shadow: 0 4px 10px rgba(16, 185, 129, 0.3);">
            <h1 style="color: white !important; margin:0; font-size: 2.5rem;">{welcome_text}</h1>
            <p style="color: white !important; opacity: 0.9; font-size: 1.1rem; margin-top: 10px;">{t('tagline')}</p>
        </div>
    """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)

    txt_voice = t("menu.voice_assistant")
    sub_voice = "Speak symptoms\nलक्षण बोलें"

    txt_check = t("menu.symptom_checker")
    sub_check = "Check remedies\nउपाय देखें"

    txt_asha = t("menu.asha_workers")
    sub_asha = "Call Help\nमदद बुलाएं"

    with col1:
        if st.button(f"{txt_voice}\n\n{sub_voice}", use_container_width=True, key="btn_voice"):
            st.session_state.navigate_to = "voice_assistant"
            st.rerun()

    with col2:
        if st.button(f"{txt_check}\n\n{sub_check}", use_container_width=True, key="btn_symptom"):
            st.session_state.navigate_to = "symptom_checker"
            st.rerun()

    with col3:
        if st.button(f"{txt_asha}\n\n{sub_asha}", use_container_width=True, key="btn_asha"):
            st.session_state.navigate_to = "asha_workers"
            st.rerun()

# --- VOICE ASSISTANT ---
elif selection == "voice_assistant":
    # Don't render any heading outside the card
    c1, c2, c3 = st.columns([1, 2, 1])

    with c2:
        st.markdown('<div class="feature-card">', unsafe_allow_html=True)
        
        # Beautiful bilingual instructions
        if st.session_state.language == "en":
            st.markdown(
                """
                <div class="voice-recorder-container">
                    <div class="voice-instructions">
                        <h3>🎤 Voice Assistant</h3>
                        <p>Follow these simple steps:</p>
                        <div class="voice-steps">
                            <span class="voice-step">1. Tap Microphone</span>
                            <span class="voice-step">2. Wait 1 Second</span>
                            <span class="voice-step">3. Speak Clearly</span>
                        </div>
                        <p style="margin-top: 1rem; font-size: 0.95rem;">
                            Describe your symptoms in your own words and I'll help you find remedies.
                        </p>
                    </div>
                    <div class="recorder-wrapper">
                """,
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                """
                <div class="voice-recorder-container">
                    <div class="voice-instructions">
                        <h3>🎤 वॉयस असिस्टेंट</h3>
                        <p>ये आसान स्टेप्स फॉलो करें:</p>
                        <div class="voice-steps">
                            <span class="voice-step">1. माइक दबाएं</span>
                            <span class="voice-step">2. 1 सेकंड रुकें</span>
                            <span class="voice-step">3. साफ बोलें</span>
                        </div>
                        <p style="margin-top: 1rem; font-size: 0.95rem;">
                            अपने लक्षणों को अपनी भाषा में बताएं और मैं आपको उपाय खोजने में मदद करूंगा।
                        </p>
                    </div>
                    <div class="recorder-wrapper">
                """,
                unsafe_allow_html=True
            )

        # Microphone recorder centered
        audio_bytes = audio_recorder(
            text="", 
            icon_size="3x", 
            neutral_color="#10b981", 
            recording_color="#ef4444"
        )
        
        st.markdown("</div></div></div>", unsafe_allow_html=True)

        if audio_bytes:
            st.markdown('<div class="feature-card">', unsafe_allow_html=True)
            with st.spinner(
                "Analyzing..."
                if st.session_state.language == "en"
                else "विश्लेषण हो रहा है..."
            ):
                transcript = voice_service.transcribe_audio(
                    audio_bytes, st.session_state.language
                )

            if transcript:
                you_said = (
                    "You said" if st.session_state.language == "en" else "आपने कहा"
                )
                st.success(f"🗣️ {you_said}: **{transcript}**")

                conditions = data_repo.get_conditions()
                found = False
                transcript_lower = transcript.lower()
                
                # Try to match keywords
                for cond in conditions:
                    keywords = cond.get("keywords", [])
                    # Check if any keyword matches
                    if any(k.lower() in transcript_lower for k in keywords):
                        found = True
                        details = cond[st.session_state.language]
                        st.markdown(f"### 💊 {details['name']}")
                        st.info(details["advice"])
                        audio_fp = voice_service.text_to_speech(
                            details["advice"], st.session_state.language
                        )
                        if audio_fp:
                            st.audio(audio_fp, format="audio/mp3", start_time=0)
                        break

                if not found:
                    # Provide helpful message with suggestion
                    if st.session_state.language == "en":
                        st.warning(
                            "⚠️ No remedy found. Try describing your symptoms differently, "
                            "or check the Symptom Checker page for available remedies."
                        )
                    else:
                        st.warning(
                            "⚠️ कोई उपाय नहीं मिला। कृपया अपने लक्षणों को अलग तरीके से बताएं, "
                            "या उपलब्ध उपायों के लिए सिम्पटम चेकर पेज देखें।"
                        )
                    
                    # Show what keywords are available for debugging
                    if conditions:
                        st.info(
                            f"💡 Available keywords: {', '.join(conditions[0].get('keywords', []))}"
                            if st.session_state.language == "en"
                            else f"💡 उपलब्ध कीवर्ड: {', '.join(conditions[0].get('keywords', []))}"
                        )
            else:
                st.error(
                    "Audio not clear."
                    if st.session_state.language == "en"
                    else "ऑडियो स्पष्ट नहीं है।"
                )
            st.markdown("</div>", unsafe_allow_html=True)

# --- SYMPTOM CHECKER ---
elif selection == "symptom_checker":
    st.markdown(f"## {t('menu.symptom_checker')}")

    col_search, col_results = st.columns([1, 2])
    search_label = "Search" if st.session_state.language == "en" else "खोजें"

    with col_search:
        st.markdown(f"### {search_label}")
        search_query = st.text_input(
            "Search", 
            placeholder="Type symptoms..." if st.session_state.language == "en" else "लक्षण टाइप करें...", 
            label_visibility="collapsed"
        )

        if search_query:
            suggestions = logic.fuzzy_search_symptoms(
                search_query, st.session_state.language
            )
            if suggestions:
                matches_text = "Matches" if st.session_state.language == "en" else "मिलान"
                st.write(f"{matches_text}: **{', '.join(suggestions)}**")

        st.markdown("---")
        common_symptoms_text = "Common Symptoms" if st.session_state.language == "en" else "सामान्य लक्षण"
        with st.expander(common_symptoms_text):
            symptoms_list = data_repo.get_symptoms()[st.session_state.language]
            for s in symptoms_list:
                st.write(f"- {s}")

    with col_results:
        remedies_text = "Ayurvedic Remedies" if st.session_state.language == "en" else "आयुर्वेदिक उपाय"
        st.markdown(f"### {remedies_text}")
        conditions = data_repo.get_conditions()
        for cond in conditions:
            details = cond[st.session_state.language]
            if search_query and not any(
                k in search_query.lower() for k in cond["keywords"]
            ):
                continue

            with st.expander(f"💊 {details['name']}", expanded=bool(search_query)):
                st.write(details["advice"])
                listen_text = "🔊 Listen" if st.session_state.language == "en" else "🔊 सुनें"
                if st.button(listen_text, key=f"tts_{cond['id']}"):
                    audio_fp = voice_service.text_to_speech(
                        details["advice"], st.session_state.language
                    )
                    if audio_fp:
                        st.audio(audio_fp, format="audio/mp3")

# --- ASHA WORKERS ---
elif selection == "asha_workers":
    st.markdown(f"## {t('menu.asha_workers')}")

    workers = data_repo.get_asha_workers()
    cols = st.columns(2)
    call_txt = "Call Now" if st.session_state.language == "en" else "अभी कॉल करें"

    for idx, w in enumerate(workers):
        with cols[idx % 2]:
            status_emoji = "✅" if w["available"] else "❌"
            status_text = "Available" if w["available"] else "Busy"
            if st.session_state.language == "hi":
                status_text = "उपलब्ध" if w["available"] else "व्यस्त"

            st.markdown(
                f"""
                <div class="asha-card">
                    <h3>👤 {w['name']}</h3>
                    <p><strong>📍 {w['village']}</strong></p>
                    <p>{status_emoji} {status_text}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<a href="tel:{w["phone"]}" class="call-btn">📞 {call_txt}</a>',
                unsafe_allow_html=True,
            )

# --- FOOTER ---
st.markdown("---")
st.markdown(
    """
    <div style="text-align: center; color: gray; padding: 2rem;">
        <p>© 2025 RAHAT - Rural Healthcare AI</p>
    </div>
""",
    unsafe_allow_html=True,
)