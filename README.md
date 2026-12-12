# College FAQ Chatbot 🎓

## Project Overview
The College FAQ Chatbot is a Retrieval-Augmented Generation (RAG) application that answers questions using a college FAQ dataset.

It uses Sentence Transformers for text embeddings, ChromaDB for vector search, Groq API for generating answers, and Streamlit for the user interface.

## Technologies Used
- Python
- Pandas
- Sentence Transformers
- ChromaDB
- Groq API
- Streamlit

## Project Features
- Loads college FAQ data from a CSV file.
- Converts questions and answers into embeddings.
- Retrieves relevant information using ChromaDB.
- Generates answers using the Groq API.
- Provides a fallback response when information is not found in the dataset.

## Project Structure
```text
college-rag-chatbot/
├── data/
│   └── college_faq.csv
├── chatbot_answer.png.png
├── fallback_test.png.png
├── app.py
├── requirements.txt
├── README.md
├── test_report.md
└── .gitignore
```

## How to Run the Project

1. Clone the repository:
```bash
git clone https://github.com/Minnu2004/college-rag-chatbot.git
```

2. Open the project folder:
```bash
cd college-rag-chatbot
```

3. Create and activate a virtual environment:
```bash
python -m venv .venv
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Create a `.env` file in the project root and add your Groq API key:
```text
GROQ_API_KEY=your_groq_api_key
```

6. Run the application:
```bash
streamlit run app.py
```

## Fallback Response
If the requested information is not available in the dataset, the chatbot responds:

"I could not find this information in the provided dataset."

## Testing
The chatbot was tested with college-related questions and an out-of-dataset question. Refer to `test_report.md` for the test results.

## Author
Student Project - AI/ML Trainee Assignment
