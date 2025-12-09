import requests
import json
import streamlit as st
import shutil
from dotenv import load_dotenv
from utils.fileIOUtils import *
from utils.testParser import *
from utils.graphUtils import *

load_dotenv()

# Create a temporary directory to store the json response
project_dir = os.path.dirname(os.path.abspath(__file__))
temp_dir = os.path.join(project_dir, "temp")

st.set_page_config(page_title="AI Test Case Generator", layout="wide")
st.title("🤖 AI-Powered Test Genie")
st.write("Paste a UI screen description or API spec to auto-generate professional test cases.")

API_KEY = os.getenv("COHERE_API_KEY")
ENDPOINT = "https://api.cohere.ai/v2/chat"
MODEL = "command-a-03-2025"

prompt_template = load_prompt_template()
print(f"System Prompt Template: {prompt_template}")

col1, col2 = st.columns([1.5, 0.8])

with col1:
    input_text = st.text_area("Enter UI description:", height=380)
    generate = st.button("Generate Test Cases", type="primary")

# --- Handle generation ---
if generate and input_text.strip():
    with st.spinner("Generating test cases..."):
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "accept": "application/json",
            "content-type": "application/json"
        }
        payload = {
            "model": MODEL,
            "messages": [
                {"role": "system", "content": prompt_template},
                {"role": "user", "content": input_text}
            ]
        }
        response = requests.post(ENDPOINT, headers=headers, json=payload)
        data = response.json()

        # --- Save JSON temporarily ---
        os.makedirs(temp_dir, exist_ok=True)
        json_path = os.path.join(temp_dir, "testcases.json")
        with open(json_path, "w") as f:
            json.dump(data, f, indent=2)

        # --- Extract text ---
        with open(json_path, "r") as f:
            loaded_data = json.load(f)

        content = loaded_data.get("message", {}).get("content", [])
        if isinstance(content, list):
            generated_text = "\n".join(item.get("text", "") for item in content)
        elif isinstance(content, str):
            generated_text = content
        else:
            generated_text = str(content)

        # Store in session state
        st.session_state['generated_text'] = generated_text
        st.session_state['test_cases'] = parse_test_cases_from_output(generated_text)

# --- Display generated test cases from session state ---
if 'generated_text' in st.session_state:
    st.markdown("## 🧪 Generated Test Cases")
    st.markdown(st.session_state['generated_text'])

if 'test_cases' in st.session_state:
    df = pd.DataFrame(st.session_state['test_cases'])

    with col2:
        show_category_distribution_pie(df, col2)

        # CSV download
        csv_bytes = convert_to_csv(st.session_state['test_cases'])
        st.download_button(
            label="⬇️ Download Test Cases as CSV",
            data=csv_bytes,
            file_name="generated_test_cases.csv",
            mime="text/csv"
        )

# --- Cleanup temp folder safely ---
if os.path.exists(temp_dir):
    try:
        shutil.rmtree(temp_dir)
        print(f"Temporary folder '{temp_dir}' removed.")
    except Exception as e:
        print(f"Failed to remove temp folder: {e}")
