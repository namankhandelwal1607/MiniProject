# src/config.py
import os

# Google/SerpApi key (use one method)
SERPAPI_KEY = os.getenv("SERPAPI_KEY", "f488e46289cc3645c68cb1aa90923644fbd7e1df8301b904d4fb9b3ad5e1ce78")

FALSE_PHRASES = [
    "misleading","misinformation","is it","is it true","not known","no proof",
    "no known","no scientific evidence","no evidence","not verified","hoax",
    "clickbait","not proven","denied","deny","unverified","false","fake",
    "fake news","falsely","myth","ridiculous","rumour"
]
