# AI TestGenie

🤖 **AI-Powered Test Genie**  
A Streamlit-based app that automatically generates professional test cases from UI descriptions. Visualize test categories and download results as CSV.

---

## Features

- Generate test cases automatically using LLM (Cohere API). 
	- Information - https://docs.cohere.com/reference/about and https://github.com/cohere-ai/cohere-python 
- Parse and organize test cases by category (Positive, Negative, Edge).  
- Visualize category distribution using interactive charts.  
- Download test cases as CSV for further analysis.  
- Temporary files are handled automatically and cleaned up.

---

## Installation

1. **Clone the repository**

```bash
git clone https://github.com/divyatantry/AITestGenie.git
cd AITestGenie

2. Create a virtual environment (Optional)

python -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows

3. Install Dependencies

pip install -r requirements.txt


4. Set environment variables
Create a .env file in the root directory with your Cohere API key: https://dashboard.cohere.com/api-keys
COHERE_API_KEY=your_api_key_here

5. Run the Streamlit app:
streamlit run TestGenerator.py

## Project Structure

AITestGenie/
│
├── TestGenerator.py        # Main Streamlit app
├── utils/                  # Utility modules
│   ├── fileIOUtils.py
│   ├── testParser.py
│   └── graphUtils.py
├── data/                   # Optional: store sample JSON or CSV
├── temp/                   # Temporary files (auto-created & removed)
├── requirements.txt
└── README.md

## Usage ##

Enter a UI description in the text area.

	Example: 1. Create tests for login screen. 
			 2. Create tests Amazon cart checkout screen
			 3. Create 20 tests for login screen
			 4. Create 1 tests for the checkout screen

Click Generate Test Cases.

View the generated test cases and category distribution chart.

Click Download Test Cases as CSV to save the results.

######  Future Enhancements ######

Add more graphs and graph types to capture more data - category, types of test (performance, unit, functional)
Check test case generation using API description
Add more fields and intelligence to test case
Include API and utils to import these test cases into a tool used by an organization (TestRail, JIRA etc)



