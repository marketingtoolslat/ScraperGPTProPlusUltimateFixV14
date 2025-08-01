import gradio as gr

def greet(name):
    return f"Hola {name}, bienvenido a ScraperGPT Pro++"

iface = gr.Interface(fn=greet, inputs="text", outputs="text")
app = gr.mount_gradio_app(app=None, blocks=iface, path="/")
