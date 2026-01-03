import argparse
import sys
from engine import ImageGenerator
import time

def main():
    parser = argparse.ArgumentParser(description="Advanced Text-to-Image Generator CLI")
    parser.add_argument("--prompt", type=str, required=True, help="Text prompt for image generation")
    parser.add_argument("--negative_prompt", type=str, default=None, help="Negative prompt")
    parser.add_argument("--steps", type=int, default=30, help="Number of inference steps")
    parser.add_argument("--scale", float, default=7.5, help="Guidance scale")
    parser.add_argument("--output", type=str, default=None, help="Output filename")
    
    args = parser.parse_args()
    
    try:
        generator = ImageGenerator()
        
        start_time = time.time()
        image = generator.generate(
            prompt=args.prompt,
            negative_prompt=args.negative_prompt,
            num_inference_steps=args.steps,
            guidance_scale=args.scale
        )
        
        if image:
            filename = args.output if args.output else f"gen_{int(time.time())}.png"
            generator.save_image(image, filename)
            print(f"Success! Generation took {time.time() - start_time:.2f} seconds.")
        else:
            print("Failed to generate image.")
            
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
