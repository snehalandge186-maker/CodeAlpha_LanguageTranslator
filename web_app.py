
import streamlit as st
from deep_translator import MyMemoryTranslator

# Page settings
st.set_page_config(
    page_title="Marathi Translator",
    page_icon="🌐",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.title {
    text-align: center;
    color: #234e70;
    font-size: 38px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #555;
    font-size: 17px;
}
.stButton button {
    width: 100%;
    background-color: #234e70;
    color: white;
    border-radius: 10px;
    height: 45px;
    font-size: 18px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="title">🌐 Marathi Language Translator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Translate English into Marathi easily</div>',
    unsafe_allow_html=True
)

st.write("")
st.divider()

# Input section
st.subheader("📝 Enter English Text")

text = st.text_area(
    "Your English text",
    placeholder="Example: Good Morning, How are you?",
    height=150,
    label_visibility="collapsed"
)

# Translation function
def translate_text(input_text):
    translator = MyMemoryTranslator(
        source="en-GB",
        target="mr-IN"
    )
    return translator.translate(input_text)

# Translate button
if st.button("🌍 Translate Now"):

    if not text.strip():
        st.warning("Please enter English text first.")

    else:
        try:
            with st.spinner("Translating your text..."):

                result = translate_text(text.strip())

            if not result:
                st.error("Translation unavailable. Please try again.")

            else:
                st.success("Translation completed successfully!")

                st.subheader("✨ Marathi Translation")

                st.text_area(
                    "Translated result",
                    value=result,
                    height=150,
                    label_visibility="collapsed"
                )

                st.download_button(
                    label="📥 Download Translation",
                    data=result,
                    file_name="marathi_translation.txt",
                    mime="text/plain",
                    use_container_width=True
                )

        except Exception as error:
            st.error(f"Translation Error: {error}")

st.divider()

# Footer
st.markdown(
    "<center>Developed using Python and Streamlit</center>",
    unsafe_allow_html=True
)

st.markdown(
    "<center>CodeAlpha Artificial Intelligence Internship Project</center>",
    unsafe_allow_html=True
)
