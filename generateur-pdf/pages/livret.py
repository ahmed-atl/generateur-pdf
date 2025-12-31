import streamlit as st
from generators.livret.bachelor import generer_livret_bachelor
from generators.livret.mco import generer_livret_mco
from generators.livret.ndrc import generer_livret_ndrc
from generators.livret.tp_ntc import generer_livret_tp_ntc

def show():

    # ==================================================
    # TITRE DE LA PAGE (SANS LOGO)
    # ==================================================
    st.markdown("<h1>LIVRETS D'APPRENTISSAGE</h1>", unsafe_allow_html=True)

    st.markdown('<div class="spacer-medium"></div>', unsafe_allow_html=True)

    # ==================================================
    # GRILLE 2x2
    # ==================================================
    col1, col2 = st.columns(2, gap="large")

    # ===== BACHELOR =====
    with col1:
        st.markdown('<div class="content-section">', unsafe_allow_html=True)
        st.markdown("<h2 style='text-align: center;'>🎓 BACHELOR</h2>", unsafe_allow_html=True)

        if st.button("🚀 GÉNÉRER", key="btn_bachelor", use_container_width=True):
            with st.spinner("⏳ Génération en cours..."):
                try:
                    result = generer_livret_bachelor()
                    st.success(f"✅ {len(result)} livrets générés !")

                    st.markdown('<div class="spacer-small"></div>', unsafe_allow_html=True)

                    for filename, bytesio in result:
                        st.download_button(
                            label=f"📄 {filename}",
                            data=bytesio,
                            file_name=filename,
                            mime="application/pdf",
                            key=f"dl_bachelor_{filename}",
                            use_container_width=True
                        )
                except Exception as e:
                    st.error(f"❌ Erreur : {e}")

        st.markdown('</div>', unsafe_allow_html=True)

    # ===== MCO =====
    with col2:
        st.markdown('<div class="content-section">', unsafe_allow_html=True)
        st.markdown("<h2 style='text-align: center;'>💼 MCO</h2>", unsafe_allow_html=True)

        if st.button("🚀 GÉNÉRER", key="btn_mco", use_container_width=True):
            with st.spinner("⏳ Génération en cours..."):
                try:
                    result = generer_livret_mco()
                    st.success(f"✅ {len(result)} livrets générés !")

                    st.markdown('<div class="spacer-small"></div>', unsafe_allow_html=True)

                    for filename, bytesio in result:
                        st.download_button(
                            label=f"📄 {filename}",
                            data=bytesio,
                            file_name=filename,
                            mime="application/pdf",
                            key=f"dl_mco_{filename}",
                            use_container_width=True
                        )
                except Exception as e:
                    st.error(f"❌ Erreur : {e}")

        st.markdown('</div>', unsafe_allow_html=True)

    col3, col4 = st.columns(2, gap="large")

    # ===== NDRC =====
    with col3:
        st.markdown('<div class="content-section">', unsafe_allow_html=True)
        st.markdown("<h2 style='text-align: center;'>🎯 NDRC</h2>", unsafe_allow_html=True)

        if st.button("🚀 GÉNÉRER", key="btn_ndrc", use_container_width=True):
            with st.spinner("⏳ Génération en cours..."):
                try:
                    result = generer_livret_ndrc()
                    st.success(f"✅ {len(result)} livrets générés !")

                    st.markdown('<div class="spacer-small"></div>', unsafe_allow_html=True)

                    for filename, bytesio in result:
                        st.download_button(
                            label=f"📄 {filename}",
                            data=bytesio,
                            file_name=filename,
                            mime="application/pdf",
                            key=f"dl_ndrc_{filename}",
                            use_container_width=True
                        )
                except Exception as e:
                    st.error(f"❌ Erreur : {e}")

        st.markdown('</div>', unsafe_allow_html=True)

    # ===== TP NTC =====
    with col4:
        st.markdown('<div class="content-section">', unsafe_allow_html=True)
        st.markdown("<h2 style='text-align: center;'>🔧 TP NTC</h2>", unsafe_allow_html=True)

        if st.button("🚀 GÉNÉRER", key="btn_tp", use_container_width=True):
            with st.spinner("⏳ Génération en cours..."):
                try:
                    result = generer_livret_tp_ntc()
                    st.success(f"✅ {len(result)} livrets générés !")

                    st.markdown('<div class="spacer-small"></div>', unsafe_allow_html=True)

                    for filename, bytesio in result:
                        st.download_button(
                            label=f"📄 {filename}",
                            data=bytesio,
                            file_name=filename,
                            mime="application/pdf",
                            key=f"dl_tp_{filename}",
                            use_container_width=True
                        )
                except Exception as e:
                    st.error(f"❌ Erreur : {e}")

        st.markdown('</div>', unsafe_allow_html=True)