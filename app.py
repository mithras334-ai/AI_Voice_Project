import gradio as gr

def process(audio):
    if audio is None:
        return "No audio uploaded", "No summary generated"

    return "Audio uploaded successfully!", "Sample AI summary generated."

demo = gr.Interface(
    fn=process,
    inputs=gr.Audio(type="filepath"),
    outputs=[
        gr.Textbox(label="Transcript"),
        gr.Textbox(label="Summary")
    ],
    title="AI Voice Notes Transcriber and Assistant",
)

demo.launch()