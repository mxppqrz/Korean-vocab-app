from google import genai
import json
import pandas as pd


def clean_response(response):
    for i in response:
        i = i.strip().lower()
    return response