# ✅ SETUP CHECKLIST

Use this checklist to ensure everything is properly configured before running the project.

## 📋 Pre-Installation Checklist

- [ ] Python 3.10 or higher installed
  ```powershell
  python --version
  ```

- [ ] pip package manager available
  ```powershell
  pip --version
  ```

- [ ] In the correct directory
  ```powershell
  cd d:\AI_Team\guide_creator_flow
  ```

## 📦 Installation Checklist

- [ ] Dependencies installed
  ```powershell
  pip install -r requirements.txt
  ```

- [ ] Verify CrewAI installation
  ```powershell
  python -c "import crewai; print('✅ CrewAI installed')"
  ```

- [ ] Verify LangChain installation
  ```powershell
  python -c "import langchain_openai; print('✅ LangChain installed')"
  ```

## 🔑 API Configuration Checklist

- [ ] Have OpenAI API key (or GitHub Models API key)
  - Get it from: https://github.com/marketplace/models

- [ ] `.env` file exists in project root

- [ ] Added `OPENAI_API_KEY` to `.env`
  ```env
  OPENAI_API_KEY=your-actual-key-here
  ```

- [ ] (Optional) Image generation API key added
  - [ ] Segmind: `SEGMIND_API_KEY=...`
  - [ ] Nano Banana: `NANO_BANANA_API_KEY=...`
  - [ ] Stability AI: `STABILITY_API_KEY=...`

## 📁 File Structure Checklist

- [ ] `main.py` exists
- [ ] `crews/instagram_crew/instagram_crew.py` exists
- [ ] `crews/instagram_crew/config/agents.yaml` exists
- [ ] `crews/instagram_crew/config/tasks.yaml` exists
- [ ] `tools/custom_tool.py` exists
- [ ] All `__init__.py` files exist

## 🧪 Test Run Checklist

- [ ] Run the application
  ```powershell
  python main.py
  ```

- [ ] Application shows welcome banner

- [ ] Application asks for topic input

- [ ] Enter a test topic (e.g., "AI in Healthcare")

- [ ] All 4 agents execute successfully:
  - [ ] Research Agent completes
  - [ ] Content Writer Agent completes
  - [ ] Reviewer Agent completes
  - [ ] Image Prompt Generator completes

- [ ] Output is saved to `outputs/` folder

- [ ] Content looks good and is Instagram-ready

## 🎨 Image Generation Checklist (Optional)

- [ ] At least one image API key is configured

- [ ] When prompted, select "yes" for image generation

- [ ] Images are generated successfully

- [ ] Images are saved to `generated_images/` folder

## 📖 Documentation Checklist

- [ ] Read `QUICKSTART.md` for quick overview
- [ ] Read `README.md` for full documentation
- [ ] Check `EXAMPLE_OUTPUT.md` to see expected results
- [ ] Review `SETUP.md` for detailed setup info
- [ ] Read `PROJECT_SUMMARY.md` for technical details

## 🐛 Troubleshooting Checklist

If something doesn't work:

- [ ] Check all API keys are correct in `.env`
- [ ] Verify you're in the correct directory
- [ ] Ensure all dependencies are installed
- [ ] Check Python version is 3.10+
- [ ] Look at error message for specific issue
- [ ] Review `SETUP.md` troubleshooting section

## ✅ Ready to Use Checklist

You're ready when:

- [ ] All installation checks pass
- [ ] API keys are configured
- [ ] Test run completes successfully
- [ ] Output is generated correctly
- [ ] You understand the workflow

## 🎯 Usage Tips Checklist

For best results:

- [ ] Use specific, detailed topics
- [ ] Review and customize generated content
- [ ] Test different image generation providers
- [ ] Save generated content for reuse
- [ ] Experiment with multiple topic variations

## 🚀 First Run Commands

```powershell
# Navigate to project
cd d:\AI_Team\guide_creator_flow

# Verify Python
python --version

# Install dependencies
pip install -r requirements.txt

# Edit .env file (add your API keys)
notepad .env

# Run the application
python main.py
```

## ✅ Success Indicators

You'll know everything is working when you see:

```
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║        📱 INSTAGRAM CONTENT CREATOR - AI TEAM 🤖          ║
║                                                            ║
║         Powered by CrewAI Multi-Agent System              ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝

🤖 Your AI Team:

1. 🔍 Research Agent - Gathers trending information and insights
2. ✍️  Content Writer Agent - Creates compelling captions and hashtags
3. 📝 Reviewer Agent - Polishes content for maximum engagement
4. 🎨 Image Prompt Generator - Creates detailed prompts for AI images
```

## 📞 Need Help?

- [ ] Checked `SETUP.md` troubleshooting section
- [ ] Reviewed error messages carefully
- [ ] Verified all checklist items above
- [ ] Tried reinstalling dependencies
- [ ] Checked API key validity

---

**Once all items are checked, you're ready to create amazing Instagram content! 🎉**

Run: `python main.py`
