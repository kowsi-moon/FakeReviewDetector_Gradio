
import gradio as gr
import pandas as pd
# (include all your imports and functions here)
# Copy your predict_review(), fetch_and_predict(), etc.

with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("## 🧠 Fake Review Detector")
    txt = gr.Textbox(label="Enter a review")
    out = gr.Textbox(label="Prediction")
    demo_btn = gr.Button("Predict")
    demo_btn.click(fn=predict_review, inputs=[txt], outputs=[out])

if __name__ == "__main__":
    demo.launch()
