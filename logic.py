import streamlit as st
from thefuzz import process

def fuzzy_search_symptoms(user_input, language="en"):
    from data_repo import get_symptoms
    
    db = get_symptoms()
    target_list = db["en"] if language == "en" else db["hi"]
    
    # Extract top 3 matches
    matches = process.extract(user_input, target_list, limit=3)
    
    # Return matches that are at least 60% similar
    valid_matches = [m[0] for m in matches if m[1] > 60]
    return valid_matches

def inject_pwa_code():
    pwa_html = """
    <head>
        <link rel="manifest" href="manifest.json">
        <meta name="theme-color" content="#10b981"/>
        <meta name="viewport" content="width=device-width, initial-scale=1">
    </head>
    <script>
        if ('serviceWorker' in navigator) {
            window.addEventListener('load', function() {
                navigator.serviceWorker.register('/sw.js').then(function(registration) {
                    console.log('ServiceWorker registration successful');
                }, function(err) {
                    console.log('ServiceWorker registration failed: ', err);
                });
            });
        }
    </script>
    """
    st.markdown(pwa_html, unsafe_allow_html=True)