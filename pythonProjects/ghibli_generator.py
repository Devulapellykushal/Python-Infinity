from diffusers import StableDiffusionPipeline
import torch
import gradio as gr

pipe = StableDiffusionPipeline.from_pretrained("nitrosocke/ghibli-diffusion", torch_dtype=torch.float16)
pipe.to("cuda" if torch.cuda.is_available() else "cpu")

def generate_ghibli(prompt):
    image = pipe(prompt).images[0]
    return image

def launch_app():
    gr.Interface(
        fn=generate_ghibli,
        inputs=gr.Textbox(label="Enter your Ghibli-style prompt"),
        outputs="image",
        title="Ghibli Style Image Generator",
        description="Generate images in the beautiful world of Studio Ghibli!"
    ).launch()

if __name__ == "__main__":
    launch_app()
