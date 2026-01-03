import torch
from diffusers import StableDiffusionPipeline
from PIL import Image
import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class ImageGenerator:
    def __init__(self, model_id="runwayml/stable-diffusion-v1-5", device=None):
        """
        Initializes the Stable Diffusion pipeline.
        
        Args:
            model_id (str): The Hugging Face model ID.
            device (str): The device to run the model on ('cuda' or 'cpu').
        """
        self.model_id = model_id
        if device:
            self.device = device
        else:
            self.device = "cuda" if torch.cuda.is_available() else "cpu"
        
        logger.info(f"Initializing ImageGenerator on device: {self.device}")
        
        # Load the pipeline
        try:
            self.pipe = StableDiffusionPipeline.from_pretrained(
                self.model_id, 
                torch_dtype=torch.float16 if self.device == "cuda" else torch.float32
            )
            self.pipe.to(self.device)
            logger.info("Model loaded successfully.")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise

    def generate(self, prompt, negative_prompt=None, num_inference_steps=50, guidance_scale=7.5, size=(512, 512)):
        """
        Generates an image from a text prompt.
        
        Args:
            prompt (str): The text description of the image.
            negative_prompt (str): What you don't want to see in the image.
            num_inference_steps (int): Number of denoising steps.
            guidance_scale (float): How closely to follow the prompt.
            size (tuple): (width, height) of the output image.
            
        Returns:
            PIL.Image: The generated image.
        """
        logger.info(f"Generating image for prompt: '{prompt}'")
        
        try:
            image = self.pipe(
                prompt, 
                negative_prompt=negative_prompt,
                num_inference_steps=num_inference_steps,
                guidance_scale=guidance_scale,
                width=size[0],
                height=size[1]
            ).images[0]
            return image
        except Exception as e:
            logger.error(f"Error during generation: {e}")
            return None

    def save_image(self, image, filename, output_dir="outputs"):
        """
        Saves the generated image to a file.
        """
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        path = os.path.join(output_dir, filename)
        image.save(path)
        logger.info(f"Image saved to {path}")
        return path
