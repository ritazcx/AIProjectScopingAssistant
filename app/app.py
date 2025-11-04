import streamlit as st
import requests
from openai import OpenAI
import os
from dotenv import load_dotenv

# --- Load environment variables ---
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")

# --- Initialize model clients ---
openai_client = OpenAI(api_key=OPENAI_API_KEY)

# --- Helper: Call OpenAI ---
def call_openai(prompt):
    try:
        response = openai_client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an expert AI project consultant."},
                {"role": "user", "content": prompt},
            ],
            max_tokens=800,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"❌ Error: {str(e)}"


# --- Helper: Call DeepSeek (REST API) ---
def call_deepseek(prompt):
    try:
        headers = {
            "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": "You are an AI expert helping evaluate project feasibility."},
                {"role": "user", "content": prompt},
            ],
            "max_tokens": 800,
        }
        response = requests.post("https://api.deepseek.com/chat/completions", headers=headers, json=payload)
        if response.status_code == 200:
            return response.json()["choices"][0]["message"]["content"].strip()
        else:
            return f"❌ Error: {response.status_code} - {response.text}"
    except Exception as e:
        return f"❌ Error: {str(e)}"


# --- Helper: Generate feasibility score ---
def estimate_feasibility(text):
    prompt = f"""
    Based on the following project idea, rate its feasibility from 0–100,
    considering technical complexity, data availability, and AI maturity.
    Respond in the format:
    Feasibility Score: <number>
    Rationale: <brief explanation>

    Idea: {text}
    """
    return prompt


# --- Helper: ROI estimation ---
def calculate_roi(cost, value):
    try:
        if cost <= 0:
            return 100.0
        roi = (value - cost) / cost * 100
        return round(roi, 2)
    except:
        return 0.0


# --- Streamlit UI ---
st.set_page_config(page_title="AI Project Scoping Assistant", layout="wide")

st.title("🧠 AI Project Scoping Assistant")
st.markdown("Evaluate your AI project ideas for feasibility and ROI — powered by **OpenAI** and **DeepSeek**.")

with st.sidebar:
    st.header("⚙️ Model Settings")
    model_choice = st.radio("Choose your model:", ["OpenAI (GPT-4o-mini)", "DeepSeek"])
    st.divider()
    st.header("💰 Optional ROI Inputs")
    project_cost = st.number_input("Estimated Project Cost (USD)", min_value=0, value=0, step=1000)
    project_value = st.number_input("Expected Business Value (USD)", min_value=0, value=0, step=1000)
    st.divider()
    st.markdown("✅ **Tip:** Enter both cost and value to see ROI estimation.")

st.subheader("💡 Describe Your AI Project Idea")
idea = st.text_area("Enter your idea:", placeholder="e.g., AI tool to detect machine defects in manufacturing...")

if st.button("Analyze Project 🚀", use_container_width=True):
    if not idea.strip():
        st.warning("Please enter a project idea first.")
    else:
        with st.spinner("Analyzing your idea..."):
            feasibility_prompt = estimate_feasibility(idea)

            if model_choice.startswith("OpenAI"):
                response = call_openai(feasibility_prompt)
            else:
                response = call_deepseek(feasibility_prompt)

            st.success("✅ Analysis Complete!")

            st.subheader("📊 Feasibility Analysis")
            st.markdown(response)

            if project_cost > 0 and project_value > 0:
                roi = calculate_roi(project_cost, project_value)
                st.subheader("💹 ROI Estimation")
                st.metric(label="Estimated ROI (%)", value=f"{roi}%")
                if roi > 100:
                    st.info("Excellent ROI potential! 🚀")
                elif roi > 50:
                    st.success("Good ROI potential 👍")
                else:
                    st.warning("ROI may be low — consider reducing cost or increasing business value.")

            st.download_button(
                "📥 Export Report",
                data=f"Idea:\n{idea}\n\nResponse:\n{response}",
                file_name="AI_Project_Scope_Report.txt",
                mime="text/plain",
            )

