import streamlit as st
from pathlib import Path
from generators.admission.fiche_renseignement import generer_fiches_renseignement
from generators.admission.reglement_interieur import generer_reglement_interieur
from generators.admission.fiche_detection_atre import generer_fiches_detection_atre

def show():
    # Logo centré
    logo_path = Path("assets/logos/logo 1.png")
    if logo_path.exists():
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown('<div class="logo-container">', unsafe_allow_html=True)
            st.image(str(logo_path), width=350)
            st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("<h1>DOCUMENTS D'ADMISSION</h1>", unsafe_allow_html=True)
    
    st.markdown('<div class="spacer-medium"></div>', unsafe_allow_html=True)
    
    # ===== Section 1: Fiches de renseignements =====
    st.markdown('<div class="content-section">', unsafe_allow_html=True)
    st.markdown("<h2>📋 Fiches de renseignements</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 GÉNÉRER LES FICHES", key="btn_fiches"):
            with st.spinner("⏳ Génération en cours..."):
                try:
                    result = generer_fiches_renseignement()
                    st.success(f"✅ {len(result)} fiches générées avec succès !")
                    
                    st.markdown("<h3>📥 Téléchargements</h3>", unsafe_allow_html=True)
                    st.markdown('<div class="spacer-small"></div>', unsafe_allow_html=True)
                    
                    for filename, bytesio in result:
                        st.download_button(
                            label=f"📄 {filename}",
                            data=bytesio,
                            file_name=filename,
                            mime="application/pdf",
                            key=f"dl_fiche_{filename}"
                        )
                except Exception as e:
                    st.error(f"❌ Une erreur est survenue : {e}")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # ===== Section 2: Règlements intérieurs =====
    st.markdown('<div class="content-section">', unsafe_allow_html=True)
    st.markdown("<h2>📜 Règlements intérieurs</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 GÉNÉRER LES RÈGLEMENTS", key="btn_reglement"):
            with st.spinner("⏳ Génération en cours..."):
                try:
                    result = generer_reglement_interieur()
                    st.success(f"✅ {len(result)} règlements générés avec succès !")
                    
                    st.markdown("<h3>📥 Téléchargements</h3>", unsafe_allow_html=True)
                    st.markdown('<div class="spacer-small"></div>', unsafe_allow_html=True)
                    
                    for filename, bytesio in result:
                        st.download_button(
                            label=f"📄 {filename}",
                            data=bytesio,
                            file_name=filename,
                            mime="application/pdf",
                            key=f"dl_reglement_{filename}"
                        )
                except Exception as e:
                    st.error(f"❌ Une erreur est survenue : {e}")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # ===== Section 3: Fiches ATRE =====
    st.markdown('<div class="content-section">', unsafe_allow_html=True)
    st.markdown("<h2>🎯 Fiches de détection ATRE</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 GÉNÉRER LES FICHES ATRE", key="btn_atre"):
            with st.spinner("⏳ Génération en cours..."):
                try:
                    result = generer_fiches_detection_atre()
                    st.success(f"✅ {len(result)} fiches ATRE générées avec succès !")
                    
                    st.markdown("<h3>📥 Téléchargements</h3>", unsafe_allow_html=True)
                    st.markdown('<div class="spacer-small"></div>', unsafe_allow_html=True)
                    
                    for filename, bytesio in result:
                        st.download_button(
                            label=f"📄 {filename}",
                            data=bytesio,
                            file_name=filename,
                            mime="application/pdf",
                            key=f"dl_atre_{filename}"
                        )
                except Exception as e:
                    st.error(f"❌ Une erreur est survenue : {e}")
    
    st.markdown('</div>', unsafe_allow_html=True)