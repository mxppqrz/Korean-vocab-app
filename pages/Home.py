import pandas as pd
import streamlit as st
from google import genai
from google.genai import types
import json
from NLP_logic import clean_response


st.set_page_config(page_title="Korean Vocab List", layout="wide", page_icon=":material/favorite:")

@st.cache_resource
def get_client():
    return genai.Client(api_key=st.secrets["GEMINI_API_KEY"])



with st.sidebar:
    st.header("Settings")
    top_n = st.slider("Vocabularies", 5, 30, 5)

st.title("Korean Vocabularies")
st.caption("This website helps you learn Korean by summarizing Korean articles creating a vocabulary list from it.")
text = st.text_area("Article", placeholder="Paste your article here!")
if st.button(":color[Get Vocabularies]{foreground='#FFF3F2'}", type="primary"):
    prompt1 = f"summarize this news article" + text
    resp = get_client().models.generate_content(model="gemini-3.5-flash-lite", contents=prompt1,config = types.GenerateContentConfig(temperature=0, system_instruction="The response should be in English only, don't respond longer than 5sentences."))
    st.write(resp.text)
    prompt2 = f"Select {top_n} interesting vocabulary words for beginners learning Korean from the content in this news article, including their translations and parts of speech. Provide the output as a JSON list, with each entry formatted as [vocabularies, part of speech, translation].\n" + text
    response = get_client().models.generate_content(model="gemini-3.5-flash-lite", contents=prompt2,config = types.GenerateContentConfig(temperature=2, response_mime_type="application/json"))
    cleanresponse = clean_response(response.text)

    vocablist = pd.DataFrame(json.loads(cleanresponse), columns=["vocabularies", "part of speech", "translation"])
    st.dataframe(vocablist)

st.markdown("Don't know how to begin? Go to the <u>How it works</u> page.", unsafe_allow_html = True)
with st.bottom:
    st.caption("Made by Apichaya Tangsuttikul, ID: 6940260722", text_alignment= "center")