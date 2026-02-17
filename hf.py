from groq import generate_response

import re
import streamlit as st

def looks_incompleat(text: str) -> bool:
    if not text or len(text.strip()) < 10:
        return True
    t= text.strip()
    if t.endswith(("**", "*", "-", "_", ":", ",", "(", "{", "[")):
        return True
    if re.search(r"\d+\.\s*\*\*$", t):
        return True
    if not re.search(r"[.!?]\s*$", t):
        return True
    return False

def complete_answer(question: str, max_rounds: int = 2) -> str:
    base_prompt = (
        "Answer clearly in numbered points."
        "Do not cut sentences. Finish each point fully.\n\n"
        f"Question: {question}"
    )
    ans = generate_response(base_prompt, temperature=0.3, max_tokens=1024)
    rounds = 0
    while rounds < max_rounds and looks_incompleat(ans):
        cont_prompt = (
            "Continue EXACTLY from where you stopped."
            "Do NOT repeat earlier text."
            "Finish the incompleat point and compleat the answer.\n\n"
            f"Question: {question}\n\n"
            f"Answer so far:\n{ans}\n\nContinue:"
        )
        more = generate_response(cont_prompt, temperature=0.3, max_tokens=1024)