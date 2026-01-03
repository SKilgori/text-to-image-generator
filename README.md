# Advanced Text-to-Image Generator

A high-performance, modular Text-to-Image generation system built with Python, leveraging the power of Stable Diffusion and Hugging Face's `diffusers` library. This project is designed to be both a functional tool and a showcase of clean, production-ready AI engineering.

## Features

- **Core Engine**: Optimized Stable Diffusion pipeline with support for both CUDA and CPU execution.
- **RESTful API**: Built with FastAPI, providing a scalable interface for remote generation requests.
- **CLI Tool**: A convenient command-line interface for rapid local experimentation.
- **Modular Architecture**: Clean separation of concerns between model logic, API, and utilities.
- **Logging & Error Handling**: Robust logging and comprehensive error management for reliable operation.

## Project Structure

```text
text_to_image_gen/
├── src/
│   ├── engine.py      # Core generation logic
│   ├── api.py         # FastAPI implementation
│   ├── cli.py         # Command-line interface
│   └── utils.py       # Helper functions
├── outputs/           # Directory for generated images
├── requirements.txt   # Project dependencies
└── README.md          # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.10 or higher
- (Optional) NVIDIA GPU with CUDA support for faster generation

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/text-to-image-gen.git
   cd text-to-image-gen
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Usage

#### Command Line Interface (CLI)
Generate an image directly from your terminal:
```bash
python src/cli.py --prompt "A futuristic city at sunset, cyberpunk style, highly detailed" --output my_city.png
```

#### REST API
Start the API server:
```bash
python src/api.py
```
The API will be available at `http://localhost:8000`. You can access the interactive documentation at `http://localhost:8000/docs`.

## Technical Details

- **Model**: `runwayml/stable-diffusion-v1-5` (default)
- **Frameworks**: PyTorch, Diffusers, FastAPI
- **Optimization**: Uses `fp16` precision when running on CUDA to reduce memory footprint and increase speed.

## Future Roadmap

- [ ] Support for Stable Diffusion XL (SDXL).
- [ ] Integration of ControlNet for precise image manipulation.
- [ ] Web-based frontend using Streamlit or React.
- [ ] Dockerization for easy deployment.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Hugging Face for the amazing `diffusers` library.
- The Stable Diffusion community for the open-source models.
