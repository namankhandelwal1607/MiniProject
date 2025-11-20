# app.py
from src.claim_extractor import extract_claim
from src.features import extract_features   # your feature extraction code
from src.predict import predict_claim

if __name__ == "__main__":
    text = input("📰 Enter or paste your paragraph:\n\n")

    # Step 1: Use Gemini to extract the claim
    claim = extract_claim(text)
    print(f"\n🧠 Extracted Claim: {claim}")

    # Step 2: Extract features for the claim
    features = extract_features(claim)

    # Step 3: Predict with trained model
    verdict = predict_claim(features)

    print(f"\n✅ Model Verdict: {verdict}")
