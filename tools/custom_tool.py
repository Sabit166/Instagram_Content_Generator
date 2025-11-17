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
    

    
    def generate(self, prompt: str, **kwargs) -> Dict[str, Any]:
        """
        Generate image using Nano Banana API
        
        Args:
            prompt: The text prompt for image generation
            **kwargs: Additional parameters (num_images, image_size, callback_url)
        
        Returns:
            Dictionary containing success status and response data
        """
        url = "https://api.nanobananaapi.ai/api/v1/nanobanana/generate"
        
        payload = {
            "prompt": prompt,
            "numImages": kwargs.get("num_images", 1),
            "type": "TEXTTOIAMGE",
            "image_size": kwargs.get("image_size", "16:9"),
            "callBackUrl": kwargs.get("callback_url", "https://your-callback-url.com/callback")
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
                "response_data": result,
                "format": "json",
                "provider": "nano_banana"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "provider": "nano_banana"
            }
    



@tool("Image Generation Tool")
def generate_image(prompt: str) -> str:
    """
    Generate an image from a text prompt using Nano Banana API.
    
    Args:
        prompt: Detailed text description of the image to generate
    
    Returns:
        Status message about the image generation result
    """
    try:
        tool = ImageGenerationTool()
        result = tool.generate(prompt)
        
        if result["success"]:
            return f"Image generated successfully using Nano Banana API."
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
    # Test the tool with Nano Banana
    test_prompt = "A futuristic electric car driving through a neon-lit city at night, cinematic photography, high detail, 4k"
    
    tool = ImageGenerationTool()
    result = tool.generate(test_prompt)
    
    if result["success"]:
        print("Image generated successfully using Nano Banana!")
        print(f"Response: {result.get('response_data')}")
    else:
        print(f"Generation failed: {result.get('error')}")
