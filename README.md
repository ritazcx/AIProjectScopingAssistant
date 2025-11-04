# 🧠 AI Project Scoping Assistant

A lightweight AI-powered tool to **evaluate project ideas for feasibility and ROI**, supporting both **OpenAI** and **DeepSeek** models.

---

## 🚀 Demo
👉 [Live App on Streamlit](https://your-app-name.streamlit.app) *(Add your URL after deployment)*

---

## 🎯 Features

✅ Multi-model support — switch between **OpenAI** and **DeepSeek**  
✅ Automatic **feasibility scoring** (0–100)  
✅ **ROI estimation** based on cost and business value  
✅ Downloadable project evaluation report  
✅ Fast, responsive UI built with **Streamlit**

---

## 🛠️ Tech Stack
- **Frontend:** Streamlit  
- **Backend Models:** OpenAI API / DeepSeek API  
- **Language:** Python 3.9+  

---

## ⚙️ Setup

```bash
# 1️⃣ Clone the repo
git clone https://github.com/ritazcx/AIProjectScopingAssistant.git
cd AIProjectScopingAssistant

# 2️⃣ Create & activate a virtual environment
python3 -m venv venv
source venv/bin/activate   # (Mac/Linux)
venv\Scripts\activate      # (Windows)

# 3️⃣ Install dependencies
pip install -r requirements.txt

# 4️⃣ Add your API keys in .env
OPENAI_API_KEY=your_openai_key
DEEPSEEK_API_KEY=your_deepseek_key

# 5️⃣ Run the app
streamlit run app/app.py

