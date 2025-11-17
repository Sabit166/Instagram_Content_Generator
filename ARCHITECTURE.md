# 🎨 System Architecture Diagram

## High-Level Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INPUT                              │
│                     (Instagram Topic)                            │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                       MAIN.PY                                   │
│              (Entry Point & Orchestration)                       │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                  INSTAGRAM CREW                                 │
│              (CrewAI Orchestration Layer)                        │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              AGENT CONFIGURATION                         │  │
│  │          (agents.yaml + tasks.yaml)                      │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────────────┘
                         │
         ┌───────────────┼───────────────┐
         │               │               │
         ▼               ▼               ▼
    [GPT-4o]        [GPT-4o]        [GPT-4o]
         │               │               │
         ▼               ▼               ▼
┌─────────────┐  ┌──────────────┐  ┌──────────────┐
│   AGENT 1   │  │   AGENT 2    │  │   AGENT 3    │
│             │  │              │  │              │
│  RESEARCH   │→ │   WRITER     │→ │   REVIEWER   │
│   AGENT     │  │    AGENT     │  │    AGENT     │
│             │  │              │  │              │
│ 🔍 Gathers  │  │ ✍️  Creates   │  │ 📝 Polishes  │
│ information │  │  captions    │  │   content    │
│ & trends    │  │  & hashtags  │  │              │
└─────────────┘  └──────────────┘  └──────┬───────┘
                                           │
                                           ▼
                                  ┌──────────────┐
                                  │   AGENT 4    │
                                  │              │
                                  │IMAGE PROMPT  │
                                  │  GENERATOR   │
                                  │              │
                                  │ 🎨 Creates   │
                                  │ 3 detailed   │
                                  │   prompts    │
                                  └──────┬───────┘
                                         │
                                         ▼
                        ┌────────────────────────────┐
                        │  IMAGE GENERATION TOOL     │
                        │  (custom_tool.py)          │
                        └────────────────────────────┘
                                         │
              ┌──────────────────────────┼──────────────────────┐
              │                          │                      │
              ▼                          ▼                      ▼
     ┌─────────────┐          ┌──────────────┐       ┌─────────────┐
     │  Segmind    │          │ Nano Banana  │       │ Stability   │
     │     API     │          │     API      │       │     AI      │
     └──────┬──────┘          └──────┬───────┘       └──────┬──────┘
            │                        │                      │
            └────────────────────────┼──────────────────────┘
                                     │
                                     ▼
                        ┌────────────────────────┐
                        │   GENERATED IMAGES     │
                        │  (2-3 images saved)    │
                        └────────────────────────┘
                                     │
                                     ▼
                        ┌────────────────────────────────────┐
                        │    COMPLETE INSTAGRAM PACKAGE      │
                        │                                    │
                        │  ✅ Short-form caption             │
                        │  ✅ Long-form caption              │
                        │  ✅ 15-20 hashtags                 │
                        │  ✅ Call-to-action                 │
                        │  ✅ 2-3 AI-generated images        │
                        │  ✅ Research brief                 │
                        │  ✅ Editor notes                   │
                        └────────────────────────────────────┘
                                     │
                                     ▼
                        ┌────────────────────────┐
                        │    OUTPUT FILES        │
                        │                        │
                        │  📁 outputs/           │
                        │  📁 generated_images/  │
                        └────────────────────────┘
```

## Agent Communication Flow

```
Research Agent
    │
    │ Produces: Research Brief
    │   - Key insights
    │   - Statistics
    │   - Trending hashtags
    │   - Target audience
    │
    ▼
Writer Agent (receives Research Brief as context)
    │
    │ Produces: Draft Content
    │   - Short caption
    │   - Long caption
    │   - Hashtags
    │   - CTA
    │
    ▼
Reviewer Agent (receives Research Brief + Draft Content)
    │
    │ Produces: Polished Content
    │   - Edited captions
    │   - Refined hashtags
    │   - Improved CTA
    │   - Editor notes
    │
    ▼
Image Prompt Generator (receives Research Brief + Polished Content)
    │
    │ Produces: Image Prompts
    │   - Hero image prompt
    │   - Detail image prompt
    │   - Lifestyle image prompt
    │
    ▼
Image Generation Tool
    │
    │ Produces: Images
    │   - Generated from prompts
    │   - Saved to disk
    │
    ▼
Final Output Package
```

## Component Breakdown

### 1. Configuration Layer (YAML)

```
agents.yaml
    │
    ├─► research_agent
    │   ├── role: "Topic Research Specialist"
    │   ├── goal: "Gather comprehensive information..."
    │   └── backstory: "Expert researcher..."
    │
    ├─► content_writer_agent
    │   ├── role: "Instagram Content Creator"
    │   ├── goal: "Write compelling captions..."
    │   └── backstory: "Seasoned Instagram writer..."
    │
    ├─► reviewer_agent
    │   ├── role: "Content Editor"
    │   ├── goal: "Polish content to perfection..."
    │   └── backstory: "Meticulous editor..."
    │
    └─► image_prompt_generator_agent
        ├── role: "Visual Content Designer"
        ├── goal: "Create detailed image prompts..."
        └── backstory: "Creative visual designer..."

tasks.yaml
    │
    ├─► research_task
    │   ├── description: "Conduct comprehensive research..."
    │   ├── expected_output: "Research brief with insights..."
    │   └── agent: research_agent
    │
    ├─► content_writing_task
    │   ├── description: "Create Instagram content..."
    │   ├── expected_output: "Complete post with captions..."
    │   ├── agent: content_writer_agent
    │   └── context: [research_task]
    │
    ├─► review_task
    │   ├── description: "Review and edit content..."
    │   ├── expected_output: "Polished content..."
    │   ├── agent: reviewer_agent
    │   └── context: [research_task, content_writing_task]
    │
    └─► image_prompt_generation_task
        ├── description: "Create image prompts..."
        ├── expected_output: "3 detailed prompts..."
        ├── agent: image_prompt_generator_agent
        └── context: [research_task, review_task]
```

### 2. Execution Flow

```
Step 1: User Input
    ↓
Step 2: Environment Validation
    ↓
Step 3: Crew Initialization
    ├── Load agents.yaml
    ├── Load tasks.yaml
    ├── Create Agent instances
    └── Create Task instances
    ↓
Step 4: Sequential Execution
    ├── Execute research_task
    ├── Execute content_writing_task (with research context)
    ├── Execute review_task (with research + writing context)
    └── Execute image_prompt_generation_task (with all context)
    ↓
Step 5: Image Generation (Optional)
    ├── Extract prompts from result
    ├── Call image generation API
    └── Save images to disk
    ↓
Step 6: Output Saving
    ├── Save content to outputs/
    └── Save images to generated_images/
    ↓
Step 7: Display Results
```

### 3. Data Flow Diagram

```
┌──────────────┐
│ User Topic   │
└──────┬───────┘
       │
       ▼
┌──────────────┐     ┌──────────────────┐
│ Research     │────→│ Research Data    │
│ Agent        │     │ - Facts          │
└──────────────┘     │ - Stats          │
                     │ - Hashtags       │
                     └────────┬─────────┘
                              │
                              ▼
┌──────────────┐     ┌──────────────────┐
│ Writer       │────→│ Draft Content    │
│ Agent        │     │ - Short caption  │
└──────────────┘     │ - Long caption   │
                     │ - Hashtags       │
                     └────────┬─────────┘
                              │
                              ▼
┌──────────────┐     ┌──────────────────┐
│ Reviewer     │────→│ Polished Content │
│ Agent        │     │ - Edited captions│
└──────────────┘     │ - Final hashtags │
                     │ - Editor notes   │
                     └────────┬─────────┘
                              │
                              ▼
┌──────────────┐     ┌──────────────────┐
│ Image Prompt │────→│ Image Prompts    │
│ Generator    │     │ - Prompt 1       │
└──────────────┘     │ - Prompt 2       │
                     │ - Prompt 3       │
                     └────────┬─────────┘
                              │
                              ▼
                     ┌──────────────────┐
                     │ Generated Images │
                     │ - Image 1        │
                     │ - Image 2        │
                     │ - Image 3        │
                     └──────────────────┘
```

## File Dependencies

```
main.py
    ├── imports: crews.instagram_crew.instagram_crew
    └── imports: dotenv

instagram_crew.py
    ├── imports: crewai (Agent, Task, Crew)
    ├── imports: langchain_openai (ChatOpenAI)
    ├── imports: tools.custom_tool
    ├── reads: config/agents.yaml
    └── reads: config/tasks.yaml

custom_tool.py
    ├── imports: requests
    └── uses: API keys from .env
```

## Technology Stack Layers

```
┌─────────────────────────────────────────┐
│         User Interface Layer            │
│         (main.py CLI)                   │
└─────────────────────────────────────────┘
                  │
┌─────────────────────────────────────────┐
│      Application Logic Layer            │
│      (instagram_crew.py)                │
└─────────────────────────────────────────┘
                  │
┌─────────────────────────────────────────┐
│       Agent Orchestration Layer         │
│       (CrewAI Framework)                │
└─────────────────────────────────────────┘
                  │
┌─────────────────────────────────────────┐
│         LLM Integration Layer           │
│         (LangChain + OpenAI)            │
└─────────────────────────────────────────┘
                  │
┌─────────────────────────────────────────┐
│        Configuration Layer              │
│        (YAML + Environment)             │
└─────────────────────────────────────────┘
                  │
┌─────────────────────────────────────────┐
│         External API Layer              │
│    (Image Generation APIs)              │
└─────────────────────────────────────────┘
```

---

**This architecture ensures:**
- ✅ Modularity and maintainability
- ✅ Easy configuration and customization
- ✅ Sequential workflow with context sharing
- ✅ Proper separation of concerns
- ✅ Extensibility for future features
