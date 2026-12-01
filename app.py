import pandas as pd
import streamlit as st

##Page setup##
home_page = st.Page("pages/Home.py", title="Home", icon=":material/favorite:", default=True)
how = st.Page("pages/How it works.py", title="How it works", icon=":material/star:")

pg = st.navigation(pages=[home_page, how])

pg.run()
