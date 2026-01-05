import streamlit as st
from generators.visite.guide_attestation import generer_guide_attestation
from generators.visite.compte_rendu import generer_compte_rendu

def show():
    # ==================================================
    # TITRE DE LA PAGE (SANS LOGO)
    # ==================================================
    st.markdown("<h1>DOCUMENTS DE VISITE</h1>", unsafe_allow_html=True)
    st.markdown('<div class="spacer-medium"></div>', unsafe_allow_html=True)
    
    # ==================================================
    # SECTION 1 : GUIDE & PRISE DE CONNAISSANCE
    # ==================================================
    st.markdown('<div class="content-section">', unsafe_allow_html=True)
    st.markdown("<h2>📖 Guide & Prise de connaissance</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 GÉNÉRER LES GUIDES", key="btn_guide"):
            with st.spinner("⏳ Génération en cours..."):
                try:
                    result = generer_guide_attestation()
                    st.success(f"✅ {len(result)} documents générés avec succès !")
                    
                    st.markdown("<h3>📥 Téléchargements</h3>", unsafe_allow_html=True)
                    st.markdown('<div class="spacer-small"></div>', unsafe_allow_html=True)
                    
                    for filename, bytesio in result:
                        st.download_button(
                            label=f"📄 {filename}",
                            data=bytesio,
                            file_name=filename,
                            mime="application/pdf",
                            key=f"dl_guide_{filename}"
                        )
                except Exception as e:
                    st.error(f"❌ Une erreur est survenue : {e}")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # ==================================================
    # SECTION 2 : COMPTES RENDUS DE VISITE
    # ==================================================
    st.markdown('<div class="content-section">', unsafe_allow_html=True)
    st.markdown("<h2>📝 Comptes rendus de visite</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 GÉNÉRER LES COMPTES RENDUS", key="btn_cr"):
            with st.spinner("⏳ Génération en cours..."):
                try:
                    result = generer_compte_rendu()
                    st.success(f"✅ {len(result)} comptes rendus générés avec succès !")
                    
                    st.markdown("<h3>📥 Téléchargements</h3>", unsafe_allow_html=True)
                    st.markdown('<div class="spacer-small"></div>', unsafe_allow_html=True)
                    
                    for filename, bytesio in result:
                        st.download_button(
                            label=f"📄 {filename}",
                            data=bytesio,
                            file_name=filename,
                            mime="application/pdf",
                            key=f"dl_cr_{filename}"
                        )
                except Exception as e:
                    st.error(f"❌ Une erreur est survenue : {e}")
    
    st.markdown('</div>', unsafe_allow_html=True)