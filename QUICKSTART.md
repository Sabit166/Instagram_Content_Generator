# 🚀 Quick Start Guide

Get your Instagram content creator up and running in 5 minutes!

## 1️⃣ Navigate to Project

```powershell
cd d:\AI_Team\guide_creator_flow
```

## 2️⃣ Install Dependencies

```powershell
pip install -r requirements.txt
```

## 3️⃣ Configure API Keys

Open `.env` file and add your API key:

```env
OPENAI_API_KEY=your-actual-key-here
```

**Where to get API keys:**
- OpenAI/GitHub Models: https://github.com/marketplace/models

## 4️⃣ Run the Application

```powershell
python main.py
```

## 5️⃣ Enter Your Topic

When prompted, enter a topic like:
- "The Future of Electric Cars"
- "AI in Healthcare"
- "Digital Nomad Lifestyle"

## ✅ That's It!

The system will:
- ✅ Research your topic
- ✅ Generate Instagram captions (short & long)
- ✅ Create hashtags and CTAs
- ✅ Generate image prompts
- ✅ Save everything to `outputs/` folder

## 📁 Project Structure

```
guide_creator_flow/
├── main.py                          ← RUN THIS FILE
├── .env                             ← ADD API KEYS HERE
├── requirements.txt
├── README.md                        ← Full documentation
├── SETUP.md                         ← Detailed setup guide
├── EXAMPLE_OUTPUT.md                ← See example output
│
├── crews/
│   └── instagram_crew/
│       ├── instagram_crew.py        ← Crew logic
│       └── config/
│           ├── agents.yaml          ← Agent definitions
│           └── tasks.yaml           ← Task definitions
│
└── tools/
    └── custom_tool.py               ← Image generation
```

## 🎯 The 4 AI Agents

1. **🔍 Research Agent** - Gathers information
2. **✍️ Writer Agent** - Creates captions
3. **📝 Reviewer Agent** - Polishes content
4. **🎨 Image Prompt Agent** - Generates image prompts

## 🆘 Need Help?

- **Detailed Setup**: Read `SETUP.md`
- **Example Output**: Check `EXAMPLE_OUTPUT.md`
- **Full Docs**: See `README.md`

## 🎨 Optional: Image Generation

To generate actual images, add one of these to `.env`:

```env
SEGMIND_API_KEY=your-key
# OR
STABILITY_API_KEY=your-key
```

Then select "yes" when prompted during execution.

---

**Ready to create amazing Instagram content? Run `python main.py` now! 🚀**
