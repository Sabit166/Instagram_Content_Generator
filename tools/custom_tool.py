"""
Custom Tool for Image Generation API Integration
Supports multiple text-to-image APIs: Segmind, Nano Banana, and Stability AI
"""

import os
import requests
import base64
from typing import Optional, Dict, Any
from crewai_tools import tool


class ImageGenerationTool:
    """Tool for generating images using various text-to-image APIs"""
    
    def __init__(self, api_provider: str = "segmind"):
        """
        Initialize the image generation tool
        
        Args:
            api_provider: The API provider to use ('segmind', 'nano_banana', or 'stability')
        """
        self.api_provider = api_provider.lower()
        self.api_key = self._get_api_key()
        
    def _get_api_key(self) -> str:
        """Get the appropriate API key based on the provider"""
        key_map = {
            'segmind': 'SEGMIND_API_KEY',
            'nano_banana': 'NANO_BANANA_API_KEY',
            'stability': 'STABILITY_API_KEY'
        }
        
        env_var = key_map.get(self.api_provider)
        if not env_var:
            raise ValueError(f"Unsupported API provider: {self.api_provider}")
        
        api_key = os.getenv(env_var)
        if not api_key:
            raise ValueError(f"{env_var} not found in environment variables")
        
        return api_key
    
    def generate_with_segmind(self, prompt: str, **kwargs) -> Dict[str, Any]:
        """
        Generate image using Segmind API
        
        Args:
            prompt: The text prompt for image generation
            **kwargs: Additional parameters (negative_prompt, num_images, etc.)
        """
        url = "https://api.segmind.com/v1/sd2.1-txt2img"
        
        payload = {
            "prompt": prompt,
            "negative_prompt": kwargs.get("negative_prompt", "low quality, blurry, pixelated"),
            "samples": kwargs.get("num_images", 1),
            "scheduler": kwargs.get("scheduler", "UniPC"),
            "num_inference_steps": kwargs.get("steps", 25),
            "guidance_scale": kwargs.get("guidance_scale", 7.5),
            "seed": kwargs.get("seed", -1),
            "img_width": kwargs.get("width", 1024),
            "img_height": kwargs.get("height", 1024),
        }
        
        headers = {
            "x-api-key": self.api_key,
            "Content-Type": "application/json"
        }
        
        try:
            response = requests.post(url, json=payload, headers=headers)
            response.raise_for_status()
            
            # Segmind returns base64 encoded image
            return {
                "success": True,
                "image_data": response.content,
                "format": "base64",
                "provider": "segmind"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "provider": "segmind"
            }
    
    def generate_with_nano_banana(self, prompt: str, **kwargs) -> Dict[str, Any]:
        """
        Generate image using Nano Banana API
        
        Args:
            prompt: The text prompt for image generation
            **kwargs: Additional parameters
        """
        url = "https://api.nanobanana.com/generate"
        
        payload = {
            "prompt": prompt,
            "negative_prompt": kwargs.get("negative_prompt", "low quality, blurry"),
            "width": kwargs.get("width", 1024),
            "height": kwargs.get("height", 1024),
            "num_inference_steps": kwargs.get("steps", 30),
            "guidance_scale": kwargs.get("guidance_scale", 7.5),
        }
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        try:
            response = requests.post(url, json=payload, headers=headers)
            response.raise_for_status()
            
            result = response.json()
            return {
                "success": True,
                "image_url": result.get("image_url"),
                "format": "url",
                "provider": "nano_banana"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "provider": "nano_banana"
            }
    
    def generate_with_stability(self, prompt: str, **kwargs) -> Dict[str, Any]:
        """
        Generate image using Stability AI API
        
        Args:
            prompt: The text prompt for image generation
            **kwargs: Additional parameters
        """
        url = "https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image"
        
        payload = {
            "text_prompts": [
                {
                    "text": prompt,
                    "weight": 1
                },
                {
                    "text": kwargs.get("negative_prompt", "low quality, blurry, distorted"),
                    "weight": -1
                }
            ],
            "cfg_scale": kwargs.get("guidance_scale", 7),
            "height": kwargs.get("height", 1024),
            "width": kwargs.get("width", 1024),
            "samples": kwargs.get("num_images", 1),
            "steps": kwargs.get("steps", 30),
        }
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        
        try:
            response = requests.post(url, json=payload, headers=headers)
            response.raise_for_status()
            
            result = response.json()
            return {
                "success": True,
                "image_data": result["artifacts"][0]["base64"],
                "format": "base64",
                "provider": "stability"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "provider": "stability"
            }
    
    def generate(self, prompt: str, **kwargs) -> Dict[str, Any]:
        """
        Generate image using the configured API provider
        
        Args:
            prompt: The text prompt for image generation
            **kwargs: Additional parameters specific to the provider
        """
        if self.api_provider == "segmind":
            return self.generate_with_segmind(prompt, **kwargs)
        elif self.api_provider == "nano_banana":
            return self.generate_with_nano_banana(prompt, **kwargs)
        elif self.api_provider == "stability":
            return self.generate_with_stability(prompt, **kwargs)
        else:
            return {
                "success": False,
                "error": f"Unsupported provider: {self.api_provider}"
            }


@tool("Image Generation Tool")
def generate_image(prompt: str, provider: str = "segmind") -> str:
    """
    Generate an image from a text prompt using AI image generation APIs.
    
    Args:
        prompt: Detailed text description of the image to generate
        provider: API provider to use ('segmind', 'nano_banana', or 'stability')
    
    Returns:
        Status message about the image generation result
    """
    try:
        tool = ImageGenerationTool(api_provider=provider)
        result = tool.generate(prompt)
        
        if result["success"]:
            return f"Image generated successfully using {result['provider']}. Format: {result.get('format', 'unknown')}"
        else:
            return f"Image generation failed: {result.get('error', 'Unknown error')}"
    except Exception as e:
        return f"Error in image generation: {str(e)}"


def save_generated_image(image_data: bytes, filename: str, output_dir: str = "generated_images") -> str:
    """
    Save generated image to disk
    
    Args:
        image_data: Image data as bytes or base64 string
        filename: Name for the output file
        output_dir: Directory to save the image
    
    Returns:
        Path to the saved image
    """
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)
    
    # Handle base64 encoded images
    if isinstance(image_data, str):
        image_data = base64.b64decode(image_data)
    
    with open(filepath, 'wb') as f:
        f.write(image_data)
    
    return filepath


# Example usage
if __name__ == "__main__":
    # Test the tool
    test_prompt = "A futuristic electric car driving through a neon-lit city at night, cinematic photography, high detail, 4k"
    
    tool = ImageGenerationTool(api_provider="segmind")
    result = tool.generate(test_prompt)
    
    if result["success"]:
        print("Image generated successfully!")
        if result.get("image_data"):
            saved_path = save_generated_image(result["image_data"], "test_image.png")
            print(f"Image saved to: {saved_path}")
    else:
        print(f"Generation failed: {result.get('error')}")
