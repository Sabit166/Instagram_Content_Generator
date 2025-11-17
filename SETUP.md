# 🚀 Setup and Installation Guide

## Prerequisites

Before running this project, ensure you have:
- Python 3.10 or higher installed
- pip or Poetry package manager
- API keys for:
  - OpenAI (or GitHub Models API)
  - At least one image generation API (Segmind, Nano Banana, or Stability AI)

## Step-by-Step Setup

### 1. Navigate to Project Directory

```powershell
cd d:\AI_Team\guide_creator_flow
```

### 2. Create Virtual Environment (Recommended)

```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# If you get execution policy error, run:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 3. Install Dependencies

#### Option A: Using pip (Recommended)

```powershell
pip install -r requirements.txt
```

#### Option B: Using Poetry

```powershell
poetry install
```

### 4. Configure Environment Variables

Edit the `.env` file and add your API keys:

```env
# OpenAI Configuration (Required)
OPENAI_API_KEY=your-actual-api-key-here
OPENAI_API_BASE=https://models.github.ai/inference
OPENAI_MODEL_NAME=gpt-4o

# Image Generation API (At least one required)
# Choose one or more:

# Option 1: Segmind
SEGMIND_API_KEY=your-segmind-key

# Option 2: Nano Banana
NANO_BANANA_API_KEY=your-nano-banana-key

# Option 3: Stability AI
STABILITY_API_KEY=your-stability-key
```

### 5. Test Installation

```powershell
python -c "import crewai; print('CrewAI installed successfully!')"
```

## Running the Application

### Basic Usage

```powershell
python main.py
```

The application will:
1. Ask you for a topic
2. Run the 4-agent team to generate content
3. Display the results
4. Optionally generate AI images
5. Save everything to the `outputs/` folder

### Example Topics to Try

- "The Future of Electric Cars"
- "AI in Healthcare"
- "Digital Nomad Lifestyle"
- "Sustainable Fashion Trends"
- "Plant-Based Diet Benefits"
- "Remote Work Productivity Tips"
- "Cryptocurrency Investment Guide"
- "Mental Health in the Digital Age"

## Project Structure Explained

```
guide_creator_flow/
├── .env                    # API keys and configuration
├── .gitignore             # Git ignore rules
├── pyproject.toml         # Poetry dependencies
├── requirements.txt       # Pip dependencies
├── README.md              # Project documentation
├── SETUP.md              # This file
├── main.py               # Main entry point - RUN THIS!
│
├── crews/
│   └── instagram_crew/
│       ├── __init__.py
│       ├── instagram_crew.py    # Crew orchestration logic
│       └── config/
│           ├── agents.yaml      # Agent definitions
│           └── tasks.yaml       # Task definitions
│
└── tools/
    ├── __init__.py
    └── custom_tool.py           # Image generation API integration
```

## Understanding the Agents

### 1. Research Agent 🔍
- **Role**: Topic Research Specialist
- **What it does**: Gathers trending information, statistics, and insights about your topic
- **Output**: Comprehensive research brief with key facts

### 2. Content Writer Agent ✍️
- **Role**: Instagram Content Creator
- **What it does**: Creates engaging captions (short & long form) with hashtags
- **Output**: Instagram-ready captions with CTAs

### 3. Reviewer Agent 📝
- **Role**: Content Editor
- **What it does**: Polishes content for grammar, tone, and engagement
- **Output**: Publication-ready, refined content

### 4. Image Prompt Generator Agent 🎨
- **Role**: Visual Content Designer
- **What it does**: Creates detailed AI image generation prompts
- **Output**: 2-3 optimized prompts for text-to-image APIs

## Workflow

```
User Input (Topic)
    ↓
Research Agent → Gathers information
    ↓
Content Writer → Creates captions
    ↓
Reviewer Agent → Polishes content
    ↓
Image Prompt Generator → Creates image prompts
    ↓
Image Generation API → Generates images
    ↓
Final Output Package (Saved to outputs/)
```

## Troubleshooting

### Issue: ModuleNotFoundError

**Solution:**
```powershell
pip install --upgrade -r requirements.txt
```

### Issue: OpenAI API Error

**Solution:**
- Check that your `OPENAI_API_KEY` is correct in `.env`
- Verify you have API credits/access
- Check the `OPENAI_API_BASE` URL is correct

### Issue: Image Generation Fails

**Solution:**
- Verify at least one image API key is set in `.env`
- Check API key validity
- Ensure you have credits with the provider
- Try a different provider

### Issue: "No module named 'crews'"

**Solution:**
```powershell
# Make sure you're in the project root
cd d:\AI_Team\guide_creator_flow

# Verify __init__.py files exist
ls crews\__init__.py
ls crews\instagram_crew\__init__.py
ls tools\__init__.py
```

### Issue: YAML Configuration Error

**Solution:**
- Verify `agents.yaml` and `tasks.yaml` exist in `crews/instagram_crew/config/`
- Check YAML syntax is correct (indentation matters!)

## Output Files

Generated content is saved to:
- `outputs/` - Text content files
- `generated_images/` - AI-generated images

## Getting API Keys

### OpenAI / GitHub Models
1. Visit: https://github.com/marketplace/models
2. Sign in with GitHub
3. Select a model (gpt-4o recommended)
4. Copy your API key

### Segmind
1. Visit: https://www.segmind.com/
2. Sign up for an account
3. Navigate to API Keys section
4. Copy your API key

### Stability AI
1. Visit: https://platform.stability.ai/
2. Create an account
3. Go to API Keys
4. Generate and copy key

## Tips for Best Results

1. **Be Specific with Topics**: More specific topics generate better content
   - ❌ "Technology"
   - ✅ "How AI is Transforming Healthcare Diagnostics"

2. **Review and Customize**: The AI generates great content, but add your personal touch

3. **Test Different Providers**: Each image API has different styles - experiment!

4. **Iterate**: Run multiple times with slight topic variations for options

## Advanced Configuration

### Customize Agent Behavior

Edit `crews/instagram_crew/config/agents.yaml` to modify:
- Agent roles
- Goals
- Backstories
- Expertise areas

### Customize Task Requirements

Edit `crews/instagram_crew/config/tasks.yaml` to modify:
- Task descriptions
- Expected outputs
- Context requirements

### Change LLM Model

Edit `.env`:
```env
OPENAI_MODEL_NAME=gpt-4o-mini  # Use smaller model
# or
OPENAI_MODEL_NAME=gpt-4-turbo  # Use different model
```

## Support

If you encounter issues:
1. Check this guide's troubleshooting section
2. Verify all dependencies are installed
3. Ensure API keys are correctly configured
4. Check the console output for specific error messages

## Next Steps

Once everything is working:
1. ✅ Generate content for your topics
2. ✅ Customize the output to match your brand voice
3. ✅ Generate multiple image options
4. ✅ Post to Instagram and engage!

Happy content creating! 🎉
