
# AI-Powered College Helpdesk Chatbot 🎓

## Project Overview
An AI-powered chatbot that helps students find answers to frequently asked college-related questions. It uses semantic similarity to understand student questions and retrieve relevant answers from a college FAQ dataset.

## Technologies Used
- Python
- Pandas
- NumPy
- Sentence Transformers
- FAISS
- Streamlit

## Features
- AI-based question understanding
- Semantic question matching
- Fast similarity search using FAISS
- Automated FAQ responses
- Chat history
- Clear Chat option
- Rejection of unrelated questions using a similarity threshold

## Project Structure

```text
AI-College-Helpdesk-Chatbot/
│
├── app.py
├── college_faq.csv
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/datawithsathya/AI-College-Helpdesk-Chatbot_1.git
```

2. Open the project folder:

```bash
cd AI-College-Helpdesk-Chatbot_1
```

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## Dataset
The project uses a CSV dataset containing college-related questions and answers.

Note: The current dataset contains sample college information. Replace it with verified information before real-world deployment.

## Future Improvements
- Add more college FAQs
- Connect a database
- Improve answer accuracy
- Add voice-based question input
- Deploy the application online

## Author
**DataWithSathya**
