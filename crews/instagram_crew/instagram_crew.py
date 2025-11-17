"""
Instagram Content Creation Crew
Multi-agent system for generating Instagram-ready content with AI-generated images
"""

import os
import yaml
from typing import Dict, Any
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
from tools.custom_tool import generate_image, ImageGenerationTool, save_generated_image


class InstagramCrew:
    """Instagram content creation crew with 4 specialized agents"""
    
    def __init__(self, topic: str):
        """
        Initialize the Instagram content creation crew
        
        Args:
            topic: The topic for content generation
        """
        self.topic = topic
        self.llm = self._setup_llm()
        self.agents_config = self._load_config('agents.yaml')
        self.tasks_config = self._load_config('tasks.yaml')
        
    def _setup_llm(self) -> ChatOpenAI:
        """Configure the OpenAI LLM"""
        return ChatOpenAI(
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url=os.getenv("OPENAI_API_BASE", "https://models.github.ai/inference"),
            model=os.getenv("OPENAI_MODEL_NAME", "gpt-4o"),
            temperature=0.7
        )
    
    def _load_config(self, filename: str) -> Dict[str, Any]:
        """Load YAML configuration file"""
        config_path = os.path.join(
            os.path.dirname(__file__),
            'config',
            filename
        )
        
        with open(config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    
    def _create_agents(self) -> Dict[str, Agent]:
        """Create all agents for the crew"""
        agents = {}
        
        # Research Agent
        research_config = self.agents_config['research_agent']
        agents['research'] = Agent(
            role=research_config['role'],
            goal=research_config['goal'].format(topic=self.topic),
            backstory=research_config['backstory'],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )
        
        # Content Writer Agent
        writer_config = self.agents_config['content_writer_agent']
        agents['writer'] = Agent(
            role=writer_config['role'],
            goal=writer_config['goal'].format(topic=self.topic),
            backstory=writer_config['backstory'],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )
        
        # Reviewer Agent
        reviewer_config = self.agents_config['reviewer_agent']
        agents['reviewer'] = Agent(
            role=reviewer_config['role'],
            goal=reviewer_config['goal'],
            backstory=reviewer_config['backstory'],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )
        
        # Image Prompt Generator Agent
        image_config = self.agents_config['image_prompt_generator_agent']
        agents['image_prompt'] = Agent(
            role=image_config['role'],
            goal=image_config['goal'].format(topic=self.topic),
            backstory=image_config['backstory'],
            llm=self.llm,
            verbose=True,
            allow_delegation=False,
            tools=[generate_image]
        )
        
        return agents
    
    def _create_tasks(self, agents: Dict[str, Agent]) -> Dict[str, Task]:
        """Create all tasks for the crew"""
        tasks = {}
        
        # Research Task
        research_task_config = self.tasks_config['research_task']
        tasks['research'] = Task(
            description=research_task_config['description'].format(topic=self.topic),
            expected_output=research_task_config['expected_output'].format(topic=self.topic),
            agent=agents['research']
        )
        
        # Content Writing Task
        writing_task_config = self.tasks_config['content_writing_task']
        tasks['writing'] = Task(
            description=writing_task_config['description'].format(topic=self.topic),
            expected_output=writing_task_config['expected_output'],
            agent=agents['writer'],
            context=[tasks['research']]
        )
        
        # Review Task
        review_task_config = self.tasks_config['review_task']
        tasks['review'] = Task(
            description=review_task_config['description'],
            expected_output=review_task_config['expected_output'],
            agent=agents['reviewer'],
            context=[tasks['research'], tasks['writing']]
        )
        
        # Image Prompt Generation Task
        image_task_config = self.tasks_config['image_prompt_generation_task']
        tasks['image_prompts'] = Task(
            description=image_task_config['description'].format(topic=self.topic),
            expected_output=image_task_config['expected_output'],
            agent=agents['image_prompt'],
            context=[tasks['research'], tasks['review']]
        )
        
        return tasks
    
    def run(self) -> Dict[str, Any]:
        """
        Execute the crew and generate Instagram content
        
        Returns:
            Dictionary containing all generated content and metadata
        """
        print(f"\n{'='*60}")
        print(f"🚀 Starting Instagram Content Creation for Topic: {self.topic}")
        print(f"{'='*60}\n")
        
        # Create agents and tasks
        agents = self._create_agents()
        tasks = self._create_tasks(agents)
        
        # Create the crew
        crew = Crew(
            agents=list(agents.values()),
            tasks=list(tasks.values()),
            process=Process.sequential,
            verbose=2
        )
        
        # Execute the crew
        print("\n📋 Executing crew tasks...\n")
        result = crew.kickoff()
        
        print(f"\n{'='*60}")
        print("✅ Content Generation Complete!")
        print(f"{'='*60}\n")
        
        return {
            'topic': self.topic,
            'content': result,
            'agents_used': len(agents),
            'tasks_completed': len(tasks)
        }
    
    def generate_images(self, prompts: list, provider: str = "segmind") -> list:
        """
        Generate images from prompts using the specified API
        
        Args:
            prompts: List of image generation prompts
            provider: API provider to use ('segmind', 'nano_banana', or 'stability')
        
        Returns:
            List of generated image paths
        """
        print(f"\n🎨 Generating {len(prompts)} images using {provider}...\n")
        
        image_tool = ImageGenerationTool(api_provider=provider)
        generated_images = []
        
        for i, prompt in enumerate(prompts, 1):
            print(f"Generating image {i}/{len(prompts)}...")
            result = image_tool.generate(prompt)
            
            if result['success']:
                # Save the image
                filename = f"{self.topic.replace(' ', '_').lower()}_image_{i}.png"
                
                if result.get('image_data'):
                    filepath = save_generated_image(result['image_data'], filename)
                    generated_images.append(filepath)
                    print(f"✅ Image {i} saved to: {filepath}")
                elif result.get('image_url'):
                    generated_images.append(result['image_url'])
                    print(f"✅ Image {i} URL: {result['image_url']}")
            else:
                print(f"❌ Image {i} generation failed: {result.get('error')}")
        
        return generated_images


def main():
    """Example usage of InstagramCrew"""
    # Example topic
    topic = "The Future of Electric Cars"
    
    # Create and run the crew
    crew = InstagramCrew(topic=topic)
    result = crew.run()
    
    print("\n" + "="*60)
    print("📄 FINAL RESULT")
    print("="*60)
    print(result['content'])
    
    # Example: Generate images from prompts
    # In a real scenario, you would extract prompts from the result
    example_prompts = [
        "A sleek futuristic electric car with glowing blue accents, parked in a modern city, cinematic photography, golden hour lighting, 8k, ultra detailed",
        "Close-up of an electric car charging port with LED indicators, modern industrial design, bokeh background, professional product photography",
        "Happy family inside a spacious electric SUV, road trip scene, natural lighting, lifestyle photography, warm tones"
    ]
    
    # Uncomment to generate images
    # images = crew.generate_images(example_prompts, provider="segmind")
    # print(f"\n✅ Generated {len(images)} images")


if __name__ == "__main__":
    main()
