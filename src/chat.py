# chat.py
import os
import json
import gradio as gr
from datetime import datetime
from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_MODEL, REPORTS_DIR

client = OpenAI(api_key=OPENAI_API_KEY)

def get_latest_report():
    files = sorted(os.listdir(REPORTS_DIR))
    if not files:
        return None
    with open(REPORTS_DIR + files[-1]) as f:
        return f.read()

def chat_with_user(message):
    report = get_latest_report()
    if not report:
        return "No report available yet. Try again later."

    prompt = f"""
You are a helpful assistant. Use ONLY the following report to answer the user's question.

REPORT:
{report}

USER QUESTION:
{message}
"""

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[{"role":"user","content":prompt}],
    )

    return response.choices[0].message.content

def launch_chat():
    with gr.Blocks(title="AI News Report Chatbot") as demo:
        gr.Markdown("Ask about the latest updates related to technology / AI.")

        with gr.Row():
            message = gr.Textbox(lines=1, label="message")
            output = gr.Textbox(lines=20, label="output")  # ← Larger box

        submit_btn = gr.Button("Submit")

        submit_btn.click(
            fn=chat_with_user,
            inputs=message,
            outputs=output
        )

    demo.launch()

if __name__ == "__main__":
    launch_chat()
