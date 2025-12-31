import streamlit as st
from pathlib import Path
import base64
import hashlib

# ===== Configuration de la page =====
st.set_page_config(
    page_title="Générateur de documents",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ===== SYSTÈME D'AUTHENTIFICATION =====
# Hashage sécurisé des mots de passe
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Base de données des utilisateurs (mot de passe hashés)
USERS = st.secrets["auth"]["users"]

def check_login(username, password):
    """Vérifie si le nom d'utilisateur et le mot de passe sont corrects"""
    if username in USERS:
        return USERS[username] == hash_password(password)
    return False

# ===== CSS Personnalisé =====
st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700;800&display=swap');
    
    /* Cacher la sidebar complètement */
    [data-testid="stSidebar"] {
        display: none;
    }
    
    /* Cacher les éléments Streamlit par défaut */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* SUPPRESSION DE LA BARRE SEMI-TRANSPARENTE */
    [data-testid="stHeader"] {
        display: none;
        background: none;
        height: 0;
    }
    
    /* Supprime l'espace de l'en-tête */
    .main > div:first-child {
        padding-top: 0 !important;
    }
    
    /* Supprime tous les espaces en haut */
    .main .block-container {
        padding-top: 1rem !important;
    }
    
    /* Fond dégradé */
    .stApp {
        background: linear-gradient(135deg, #3daeeb 0%, #b507fe 100%);
        font-family: 'Montserrat', sans-serif;
    }
    
    /* Container principal */
    .main .block-container {
        padding: 3rem 2rem;
        max-width: 1400px;
        margin: 0 auto;
    }
    
    /* Texte avec ombre douce */
    h1, h2, h3, p, label, div, span {
        color: white !important;
        text-shadow: 
            0 2px 4px rgba(0, 0, 0, 0.8),
            0 4px 8px rgba(0, 0, 0, 0.6);
    }
    
    /* Logo */
    .logo-container {
        display: flex;
        justify-content: center;
        align-items: center;
        margin: 0 auto 3rem auto;
        text-align: center;
    }
    
    .logo-container img {
        display: block;
        margin: 0 auto;
        filter: drop-shadow(0 10px 25px rgba(0, 0, 0, 0.5));
        cursor: pointer;
    }
    
    /* Titres */
    h1 {
        text-align: center;
        font-size: 3.5rem;
        font-weight: 800;
        margin: 2rem 0 3rem 0;
        letter-spacing: 2px;
        line-height: 1.2;
    }
    
    h2 {
        font-size: 2rem;
        font-weight: 700;
        margin: 2.5rem 0 1.5rem 0;
        letter-spacing: 1px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.2);
        padding-bottom: 1rem;
    }
    
    h3 {
        font-size: 1.5rem;
        font-weight: 600;
        margin: 2rem 0 1rem 0;
    }
    
    /* Formulaire de login */
    .login-container {
        max-width: 450px;
        margin: 10rem auto;
        background: rgba(255, 255, 255, 0.15);
        padding: 3rem;
        border-radius: 25px;
        border: 3px solid rgba(0, 0, 0, 0.8);
        backdrop-filter: blur(15px);
        box-shadow: 0 15px 50px rgba(0, 0, 0, 0.4);
    }
    
    .login-title {
        text-align: center;
        font-size: 2.5rem;
        font-weight: 800;
        margin-bottom: 2rem;
        color: white;
        text-shadow: 
            0 2px 4px rgba(0, 0, 0, 0.8),
            0 4px 8px rgba(0, 0, 0, 0.6);
    }
    
    /* Style des inputs */
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.2) !important;
        color: white !important;
        border: 2px solid rgba(0, 0, 0, 0.6) !important;
        border-radius: 12px !important;
        padding: 0.8rem !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.5);
    }
    
    .stTextInput > div > div > input::placeholder {
        color: rgba(255, 255, 255, 0.7) !important;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: rgba(255, 255, 255, 0.5) !important;
        box-shadow: 0 0 15px rgba(255, 255, 255, 0.3) !important;
    }
    
    /* Labels des inputs */
    .stTextInput > label {
        color: white !important;
        font-size: 1.1rem !important;
        font-weight: 700 !important;
        margin-bottom: 0.5rem !important;
        text-shadow: 
            0 2px 4px rgba(0, 0, 0, 0.8),
            0 4px 8px rgba(0, 0, 0, 0.6) !important;
    }
    
    /* Bouton de déconnexion */
    .logout-button {
        position: fixed;
        top: 20px;
        right: 20px;
        z-index: 1000;
    }
    
    /* Boutons principaux de la page d'accueil */
    .home-button-container {
        height: 200px;
    }
    
    .home-button-container .stButton > button {
        width: 100%;
        height: 200px !important;
        min-height: 200px !important;
        max-height: 200px !important;
        background: rgba(255, 255, 255, 0.15);
        color: white;
        border: 3px solid rgba(0, 0, 0, 0.8);
        padding: 0;
        font-size: 1.8rem;
        font-weight: 800;
        border-radius: 20px;
        cursor: pointer;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        text-shadow: 
            0 2px 4px rgba(0, 0, 0, 0.8),
            0 4px 8px rgba(0, 0, 0, 0.6);
        backdrop-filter: blur(15px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        letter-spacing: 1px;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        white-space: pre-line;
        line-height: 1.4;
    }
    
    .home-button-container .stButton > button:hover {
        background: rgba(255, 255, 255, 0.3);
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.4);
        border-color: rgba(255, 255, 255, 0.5);
    }
    
    /* Boutons liens externes */
    .link-button {
        width: 100%;
        height: 200px !important;
        min-height: 200px !important;
        max-height: 200px !important;
        background: rgba(255, 255, 255, 0.15);
        color: white;
        border: 3px solid rgba(0, 0, 0, 0.8);
        font-size: 1.8rem;
        font-weight: 800;
        border-radius: 20px;
        cursor: pointer;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        text-shadow: 
            0 2px 4px rgba(0, 0, 0, 0.8),
            0 4px 8px rgba(0, 0, 0, 0.6);
        backdrop-filter: blur(15px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        letter-spacing: 1px;
        display: flex;
        align-items: center;
        justify-content: center;
        text-decoration: none;
        line-height: 1.4;
    }
    
    .link-button:hover {
        background: rgba(255, 255, 255, 0.3);
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.4);
        border-color: rgba(255, 255, 255, 0.5);
    }
    
    .link-button:disabled {
        opacity: 0.5;
        cursor: not-allowed;
    }
    
    .link-button:disabled:hover {
        transform: none;
        background: rgba(255, 255, 255, 0.15);
    }
    
    /* Boutons d'action (générer) */
    .stButton > button {
        width: 100%;
        background: rgba(255, 255, 255, 0.2);
        color: white;
        border: 3px solid rgba(0, 0, 0, 0.7);
        padding: 1.2rem 2rem;
        font-size: 1.3rem;
        font-weight: 700;
        border-radius: 15px;
        cursor: pointer;
        transition: all 0.3s ease;
        text-shadow: 
            0 2px 4px rgba(0, 0, 0, 0.8),
            0 4px 8px rgba(0, 0, 0, 0.6);
        backdrop-filter: blur(10px);
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.25);
        margin: 0.5rem 0;
    }
    
    .stButton > button:hover {
        background: rgba(255, 255, 255, 0.35);
        transform: translateY(-3px);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
    }
    
    .stButton > button:active {
        transform: translateY(-1px);
    }
    
    /* Boutons de téléchargement */
    .stDownloadButton > button {
        background: rgba(16, 185, 129, 0.3) !important;
        color: white !important;
        border: 2px solid rgba(0, 0, 0, 0.6) !important;
        padding: 0.9rem 1.5rem !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        border-radius: 12px !important;
        cursor: pointer !important;
        transition: all 0.3s ease !important;
        text-shadow: 
            0 2px 4px rgba(0, 0, 0, 0.8),
            0 4px 8px rgba(0, 0, 0, 0.6) !important;
        backdrop-filter: blur(10px) !important;
        margin: 0.3rem 0 !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2) !important;
    }
    
    .stDownloadButton > button:hover {
        background: rgba(16, 185, 129, 0.5) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3) !important;
    }
    
    /* Messages de succès */
    .stSuccess {
        background: rgba(16, 185, 129, 0.25) !important;
        color: white !important;
        padding: 1rem 1.5rem !important;
        border-radius: 12px !important;
        border: 2px solid rgba(0, 0, 0, 0.5) !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        text-shadow: 
            0 2px 4px rgba(0, 0, 0, 0.8),
            0 4px 8px rgba(0, 0, 0, 0.6) !important;
        backdrop-filter: blur(10px) !important;
        margin: 1.5rem 0 !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2) !important;
    }
    
    /* Messages d'erreur */
    .stError {
        background: rgba(239, 68, 68, 0.25) !important;
        color: white !important;
        padding: 1rem 1.5rem !important;
        border-radius: 12px !important;
        border: 2px solid rgba(0, 0, 0, 0.5) !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        text-shadow: 
            0 2px 4px rgba(0, 0, 0, 0.8),
            0 4px 8px rgba(0, 0, 0, 0.6) !important;
        backdrop-filter: blur(10px) !important;
        margin: 1.5rem 0 !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2) !important;
    }
    
    /* Spinner de chargement */
    .stSpinner > div {
        border-top-color: white !important;
        border-right-color: rgba(255, 255, 255, 0.3) !important;
        border-bottom-color: rgba(255, 255, 255, 0.3) !important;
        border-left-color: rgba(255, 255, 255, 0.3) !important;
    }
    
    /* Sections de contenu */
    .content-section {
        background: rgba(255, 255, 255, 0.1);
        padding: 2rem;
        border-radius: 20px;
        margin: 0;
        border: 2px solid rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(15px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
    }
    
    /* Espacement */
    .spacer-small {
        height: 1.5rem;
    }
    
    .spacer-medium {
        height: 2.5rem;
    }
    
    .spacer-large {
        height: 4rem;
    }
    
    /* Animation de chargement */
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .main .block-container {
        animation: fadeIn 0.6s ease;
    }
    </style>
""", unsafe_allow_html=True)

# ===== Gestion de l'état =====
if 'page' not in st.session_state:
    st.session_state.page = 'accueil'
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'username' not in st.session_state:
    st.session_state.username = None

def navigate_to(page_name):
    st.session_state.page = page_name
    st.rerun()

def logout():
    st.session_state.logged_in = False
    st.session_state.username = None
    st.session_state.page = 'accueil'
    st.rerun()

# ===== PAGE DE LOGIN =====
if not st.session_state.logged_in:
    # Logo
    logo_path = Path("assets/logos/logo 1.png")
    if logo_path.exists():
        encoded_logo = base64.b64encode(logo_path.read_bytes()).decode()
        st.markdown(f"""
        <div class="logo-container" style="margin-top: 5rem;">
            <img src="data:image/png;base64,{encoded_logo}" width="400">
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('<div class="login-container">', unsafe_allow_html=True)
    st.markdown('<div class="login-title">🔐 CONNEXION</div>', unsafe_allow_html=True)
    
    username = st.text_input("👤 Nom d'utilisateur", key="login_username")
    password = st.text_input("🔑 Mot de passe", type="password", key="login_password")
    
    st.markdown('<div class="spacer-small"></div>', unsafe_allow_html=True)
    
    if st.button("🚀 SE CONNECTER", key="btn_login", use_container_width=True):
        if check_login(username, password):
            st.session_state.logged_in = True
            st.session_state.username = username
            st.success(f"✅ Bienvenue {username} !")
            st.rerun()
        else:
            st.error("❌ Nom d'utilisateur ou mot de passe incorrect")
    
    st.markdown('</div>', unsafe_allow_html=True)

# ===== PAGES PROTÉGÉES =====
else:
    # Bouton de déconnexion
    col_logout = st.columns([8, 1])
    with col_logout[1]:
        if st.button("🚪 Déconnexion", key="btn_logout"):
            logout()
    
    # ===== PAGE D'ACCUEIL =====
    if st.session_state.page == 'accueil':
        # Logo
        logo_path = Path("assets/logos/logo 1.png")
        if logo_path.exists():
            encoded_logo = base64.b64encode(logo_path.read_bytes()).decode()
            st.markdown(f"""
            <div class="logo-container">
                <a href="https://rush-school.com/" target="_blank">
                    <img src="data:image/png;base64,{encoded_logo}" width="450">
                </a>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<h1>GÉNÉRATEUR DE DOCUMENTS</h1>", unsafe_allow_html=True)
        
        st.markdown('<div class="spacer-large"></div>', unsafe_allow_html=True)
        
        # LIGNE 1 : 3 boutons principaux
        col1, col2, col3 = st.columns([1, 1, 1], gap="large")
        
        with col1:
            st.markdown('<div class="home-button-container">', unsafe_allow_html=True)
            if st.button("📝\n\nADMISSION", key="btn_admission_home", use_container_width=True):
                navigate_to('admission')
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown('<div class="home-button-container">', unsafe_allow_html=True)
            if st.button("👥\n\nVISITE", key="btn_visite_home", use_container_width=True):
                navigate_to('visite')
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col3:
            st.markdown('<div class="home-button-container">', unsafe_allow_html=True)
            if st.button("📘\n\nLIVRET\nD'APPRENTISSAGE", key="btn_livret_home", use_container_width=True):
                navigate_to('livret')
            st.markdown('</div>', unsafe_allow_html=True)
        
        # LIGNE 2 : 2 boutons liens
        st.markdown('<div class="spacer-large"></div>', unsafe_allow_html=True)
        
        col4, col5 = st.columns(2, gap="large")
        
        with col4:
            st.markdown("""
            <a href="https://drive.google.com/file/d/1ky704tr63-DNl0CW7m__4DyoN1zPTP9u/view"
               target="_blank" class="link-button">
                📊<br><br>FICHE DES ÉTUDIANTS
            </a>
            """, unsafe_allow_html=True)
        
        with col5:
            st.markdown("""
            <button class="link-button" disabled>
                📁<br><br>FICHE POUR LES LIVRETS<br>(bientôt disponible)
            </button>
            """, unsafe_allow_html=True)

    # ===== PAGE ADMISSION =====
    elif st.session_state.page == 'admission':
        col_back1, col_back2, col_back3 = st.columns([1, 6, 1])
        with col_back1:
            if st.button("← RETOUR", key="back_admission"):
                navigate_to('accueil')
        
        st.markdown('<div class="spacer-small"></div>', unsafe_allow_html=True)
        
        try:
            from pages.admission import show
            show()
        except Exception as e:
            st.error(f"❌ Erreur : {e}")

    # ===== PAGE VISITE =====
    elif st.session_state.page == 'visite':
        col_back1, col_back2, col_back3 = st.columns([1, 6, 1])
        with col_back1:
            if st.button("← RETOUR", key="back_visite"):
                navigate_to('accueil')
        
        st.markdown('<div class="spacer-small"></div>', unsafe_allow_html=True)
        
        try:
            from pages.visite import show
            show()
        except Exception as e:
            st.error(f"❌ Erreur : {e}")

    # ===== PAGE LIVRET =====
    elif st.session_state.page == 'livret':
        col_back1, col_back2, col_back3 = st.columns([1, 6, 1])
        with col_back1:
            if st.button("← RETOUR", key="back_livret"):
                navigate_to('accueil')
        
        st.markdown('<div class="spacer-small"></div>', unsafe_allow_html=True)
        
        try:
            from pages.livret import show
            show()
        except Exception as e:
            st.error(f"❌ Erreur : {e}")