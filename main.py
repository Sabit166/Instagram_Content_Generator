"""
Main Entry Point for Instagram Content Creator
Run this script to generate Instagram-ready content with AI
"""

import os
import sys
import warnings
from dotenv import load_dotenv
from crews.instagram_crew.instagram_crew import InstagramCrew

# Suppress warnings
warnings.filterwarnings('ignore')


def print_banner():
    """Print welcome banner"""
    banner = """
    ╔════════════════════════════════════════════════════════════╗
    ║                                                            ║
    ║        📱 INSTAGRAM CONTENT CREATOR - AI TEAM 🤖          ║
    ║                                                            ║
    ║         Powered by CrewAI Multi-Agent System              ║
    ║                                                            ║
    ╚════════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_agent_info():
    """Print information about the agents"""
    info = """
    🤖 Your AI Team:
    
    1. 🔍 Research Agent - Gathers trending information and insights
    2. ✍️  Content Writer Agent - Creates compelling captions and hashtags
    3. 📝 Reviewer Agent - Polishes content for maximum engagement
    4. 🎨 Image Prompt Generator - Creates detailed prompts for AI images
    
    """
    print(info)


def validate_environment():
    """Validate that required environment variables are set"""
    required_vars = ['OPENAI_API_KEY']
    missing_vars = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print("❌ ERROR: Missing required environment variables:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\nPlease set these variables in your .env file")
        return False
    
    # Check for Nano Banana API key
    has_image_api = os.getenv('NANO_BANANA_API_KEY')
    
    if not has_image_api:
        print("\n⚠️  WARNING: NANO_BANANA_API_KEY not found.")
        print("   Image generation will not be available.")
        print("   Add NANO_BANANA_API_KEY to your .env file to enable images.")
        print("\n   You can still generate content without images.\n")
    
    return True


def get_topic_from_user() -> str:
    """Get topic input from user"""
    print("="*60)
    print("📝 TOPIC INPUT")
    print("="*60)
    print("\nExamples of great topics:")
    print("  • The Future of Electric Cars")
    print("  • AI in Healthcare")
    print("  • Digital Nomad Lifestyle")
    print("  • Sustainable Fashion Trends")
    print("  • Plant-Based Diet Benefits")
    print("  • Remote Work Productivity Tips\n")
    
    while True:
        topic = input("Enter your topic: ").strip()
        if topic:
            return topic
        print("❌ Topic cannot be empty. Please try again.\n")


def save_output(content: str, topic: str):
    """Save generated content to a file"""
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)
    
    # Create filename from topic
    filename = f"{topic.replace(' ', '_').lower()}_content.txt"
    filepath = os.path.join(output_dir, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(f"INSTAGRAM CONTENT - {topic}\n")
        f.write("="*60 + "\n\n")
        f.write(str(content))
    
    return filepath


def extract_prompts_from_result(result_text: str) -> list:
    """
    Extract image prompts from the result text
    This is a simple implementation - can be enhanced with better parsing
    """
    prompts = []
    lines = str(result_text).split('\n')
    
    # Look for lines that seem like prompts
    current_prompt = []
    in_prompt = False
    
    for line in lines:
        line = line.strip()
        
        # Detect prompt sections
        if any(keyword in line.lower() for keyword in ['prompt 1', 'prompt 2', 'prompt 3', 'hero image', 'detail image', 'lifestyle image']):
            if current_prompt:
                prompts.append(' '.join(current_prompt))
                current_prompt = []
            in_prompt = True
            continue
        
        # If we're in a prompt section and line has content
        if in_prompt and line and not line.startswith('---'):
            # Skip lines that are just headers or explanations
            if not any(skip in line.lower() for skip in ['rationale:', 'explanation:', 'note:', '**']):
                current_prompt.append(line)
        
        # End of prompt section
        if line.startswith('---') or line.startswith('==='):
            if current_prompt:
                prompts.append(' '.join(current_prompt))
                current_prompt = []
            in_prompt = False
    
    # Add last prompt if exists
    if current_prompt:
        prompts.append(' '.join(current_prompt))
    
    # Return up to 3 prompts
    return prompts[:3]


def main():
    """Main execution function"""
    # Load environment variables
    load_dotenv()
    
    # Print banner
    print_banner()
    
    # Validate environment
    if not validate_environment():
        sys.exit(1)
    
    # Show agent info
    print_agent_info()
    
    # Get topic from user
    topic = get_topic_from_user()
    
    print(f"\n✨ Great choice! Creating content about: '{topic}'\n")
    
    try:
        # Create and run the crew
        crew = InstagramCrew(topic=topic)
        result = crew.run()
        
        # Display the result
        print("\n" + "="*60)
        print("📄 GENERATED CONTENT")
        print("="*60 + "\n")
        print(result['content'])
        
        # Save output
        saved_path = save_output(result['content'], topic)
        print(f"\n💾 Content saved to: {saved_path}")
        
        # Ask if user wants to generate images
        print("\n" + "="*60)
        print("🎨 IMAGE GENERATION")
        print("="*60)
        
        # Check if Nano Banana API is available
        has_image_api = os.getenv('NANO_BANANA_API_KEY')
        
        if has_image_api:
            generate_images = input("\nWould you like to generate images with Nano Banana? (yes/no): ").strip().lower()
            
            if generate_images in ['yes', 'y']:
                # Extract prompts from result
                prompts = extract_prompts_from_result(result['content'])
                
                if prompts:
                    print(f"\n✅ Found {len(prompts)} image prompts")
                    print("\n🎨 Generating images using Nano Banana API...")
                    
                    # Generate images
                    images = crew.generate_images(prompts)
                    
                    if images:
                        print(f"\n✅ Successfully generated {len(images)} images!")
                        for i, img_info in enumerate(images, 1):
                            print(f"   {i}. {img_info}")
                    else:
                        print("\n❌ No images were generated")
                else:
                    print("\n⚠️  Could not extract prompts from the result.")
                    print("   You can manually copy the prompts from the output above.")
        else:
            print("\n⚠️  Image generation is not available.")
            print("   Please add NANO_BANANA_API_KEY to your .env file")
        
        # Final message
        print("\n" + "="*60)
        print("✅ PROCESS COMPLETE!")
        print("="*60)
        print(f"""
Your Instagram content package is ready! 📦

✓ Content saved to: {saved_path}
✓ Agents used: {result['agents_used']}
✓ Tasks completed: {result['tasks_completed']}

Next steps:
1. Review the generated content
2. Customize as needed for your brand voice
3. Upload images to Instagram
4. Post and engage with your audience!

Thank you for using Instagram Content Creator! 🎉
        """)
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Process interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ ERROR: An unexpected error occurred:")
        print(f"   {str(e)}")
        print("\nPlease check your configuration and try again.")
        sys.exit(1)


if __name__ == "__main__":
    main()
