import streamlit as st
from PIL import Image
import tempfile
import os
import time

from svg_converter import process_image, image_to_svg

st.set_page_config(page_title="Image → SVG Pro", layout="centered")

st.title("🖼️ Conversor de Imagem para SVG")
st.write("Interface separada da lógica para melhor organização.")

uploaded_file = st.file_uploader(
    "1️⃣ Selecione uma imagem",
    type=["png", "jpg", "jpeg", "webp"]
)

mode = st.selectbox(
    "2️⃣ Modo de conversão",
    [
        "Cores completas (pixel a pixel)",
        "Monocromático",
        "Cores simplificadas"
    ]
)

mono_color = "#000000"
if mode == "Monocromático":
    mono_color = st.color_picker(
        "🎨 Cor base do monocromático",
        "#2E86C1"
    )

colors = 8
if mode == "Cores simplificadas":
    colors = st.slider(
        "Número de cores",
        2, 32, 8
    )

pixel_size = st.slider(
    "Tamanho do pixel no SVG",
    1, 10, 1
)

if uploaded_file:
    image = Image.open(uploaded_file)

    st.subheader("Pré-visualização")
    st.image(image, width=700)

    if st.button("🚀 Converter para SVG"):
        progress = st.progress(0)
        status = st.status("Iniciando...", expanded=True)
        start = time.time()

        def update_progress(v):
            progress.progress(v)

        status.update(label="🎨 Processando imagem", state="running")
        processed = process_image(image, mode, colors, mono_color)

        status.update(label="🧩 Gerando SVG", state="running")
        with tempfile.TemporaryDirectory() as tmpdir:
            svg_path = os.path.join(tmpdir, "imagem_convertida.svg")
            image_to_svg(processed, svg_path, pixel_size, update_progress)

            with open(svg_path, "rb") as f:
                svg_bytes = f.read()

        elapsed = int(time.time() - start)
        status.update(
            label=f"✅ Finalizado em {elapsed}s",
            state="complete"
        )

        st.download_button(
            "📥 Baixar SVG",
            data=svg_bytes,
            file_name="imagem_convertida.svg",
            mime="image/svg+xml"
        )
