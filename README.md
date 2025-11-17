# Instagram Content Creator - AI Team Project

An intelligent multi-agent system built with CrewAI that generates Instagram-ready content including captions, hashtags, and AI-generated images.

## 🎯 Project Overview

This project implements a 4-agent team that collaborates to produce complete Instagram posts:

- **Research Agent** - Gathers comprehensive information about the topic
- **Content Writer Agent** - Creates engaging Instagram captions (short & long form)
- **Reviewer Agent** - Edits and polishes content for quality and engagement
- **Image Prompt Generator Agent** - Creates detailed prompts for AI image generation

## 🏗️ Architecture

### Project Structure
```
AI_Team/
├── .env                          # Environment variables & API keys
├── .gitignore                    # Git ignore rules
├── pyproject.toml               # Project dependencies
├── requirements.txt             # Pip dependencies
├── README.md                    # This file
├── SETUP.md                     # Detailed setup guide
├── QUICKSTART.md                # 5-minute quick start
├── CHECKLIST.md                 # Setup verification checklist
├── EXAMPLE_OUTPUT.md            # Sample output
├── PROJECT_SUMMARY.md           # Technical summary
├── ARCHITECTURE.md              # Detailed architecture diagrams
├── main.py                      # Main entry point (RUN THIS!)
│
├── crews/
│   ├── __init__.py              # Package initialization
│   └── instagram_crew/
│       ├── __init__.py          # Package initialization
│       ├── instagram_crew.py    # Crew orchestration logic
│       └── config/
│           ├── agents.yaml      # 4 agent definitions
│           └── tasks.yaml       # 4 task definitions
│
└── tools/
    ├── __init__.py              # Package initialization
    └── custom_tool.py           # Image generation API integration
```

### System Workflow

```
User Input (Topic)
    ↓
┌─────────────────────────┐
│  1. Research Agent      │ → Gathers information, trends, hashtags
└─────────────────────────┘
    ↓ (Context passed)
┌─────────────────────────┐
│  2. Content Writer      │ → Creates captions, hashtags, CTA
└─────────────────────────┘
    ↓ (Context passed)
┌─────────────────────────┐
│  3. Reviewer Agent      │ → Edits and polishes content
└─────────────────────────┘
    ↓ (Context passed)
┌─────────────────────────┐
│  4. Image Prompt Gen    │ → Creates 3 detailed prompts
└─────────────────────────┘
    ↓
┌─────────────────────────┐
│  Image Generation API   │ → Generates 2-3 images
└─────────────────────────┘
    ↓
📦 Complete Instagram Post Package
```

### Agent Communication

Each agent receives context from previous agents:
- **Research Agent** → produces research brief
- **Writer Agent** → receives research brief → produces draft content
- **Reviewer Agent** → receives research + draft → produces polished content
- **Image Prompt Agent** → receives all context → produces image prompts

For detailed architecture diagrams, see [ARCHITECTURE.md](ARCHITECTURE.md)

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Poetry (recommended) or pip

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd AI_Team
```

2. Install dependencies:
```bash
poetry install
# OR
pip install -r requirements.txt
```

3. Configure environment variables:
   - Copy `.env.example` to `.env`
   - Add your API keys:
     - OpenAI API key (for LLM)
     - Image generation API key (Segmind, Nano Banana, or Stability AI)

### Usage

Run the main script and provide a topic:

```bash
python main.py
```

Example topics:
- "The Future of Electric Cars"
- "AI in Healthcare"
- "Digital Nomad Lifestyle"
- "Sustainable Fashion Trends"

### Output

The system generates:
- ✅ Short-form Instagram caption
- ✅ Long-form Instagram caption
- ✅ Relevant hashtags
- ✅ Call-to-action
- ✅ 2-3 AI-generated images based on detailed prompts

## 🤖 Agent Roles

### 1. Research Agent
- **Role**: Topic Research Specialist
- **Goal**: Gather accurate, trending, and engaging information
- **Output**: Comprehensive research brief with key facts and insights

### 2. Content Writer Agent
- **Role**: Instagram Content Creator
- **Goal**: Write compelling, engaging captions
- **Output**: Short and long-form captions with hashtags

### 3. Reviewer Agent
- **Role**: Content Editor
- **Goal**: Polish content for clarity, grammar, and engagement
- **Output**: Refined, publication-ready content

### 4. Image Prompt Generator Agent
- **Role**: Visual Content Designer
- **Goal**: Create detailed prompts for AI image generation
- **Output**: 2-3 optimized image generation prompts

## 🔧 Configuration

### Agents Configuration (`agents.yaml`)
Defines agent roles, goals, backstories, and capabilities.

### Tasks Configuration (`tasks.yaml`)
Specifies task descriptions, expected outputs, and agent assignments.

### Custom Tools (`custom_tool.py`)
Implements image generation API integration for:
- Segmind API
- Nano Banana API
- Stability AI / Stable Diffusion

## 📝 Example Workflow

1. **User Input**: "The Future of Electric Cars"
2. **Research Agent**: Collects latest trends, statistics, key players
3. **Writer Agent**: Creates engaging captions with hooks and CTAs
4. **Reviewer Agent**: Edits for tone, grammar, and Instagram best practices
5. **Image Prompt Generator**: Creates 3 detailed prompts
6. **System**: Generates images using selected API
7. **Output**: Complete Instagram post package ready to publish

## 🛠️ Technologies Used

- **CrewAI**: Multi-agent orchestration framework
- **LangChain**: LLM integration and chains
- **OpenAI GPT-4**: Language model for agents
- **Image Generation APIs**: Segmind/Nano Banana/Stability AI
- **Python-dotenv**: Environment management

## 📄 License

MIT License - Feel free to use and modify for your projects.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Contact

For questions or support, please open an issue in the repository.
