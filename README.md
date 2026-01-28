# 📄 FormatFix AI

**FormatFix AI** is a powerful academic formatting assistant designed to help students and researchers fix their assignment formatting in seconds. Using AI, it automatically structures your text into standard academic formats like **APA**, **IEEE**, and **Harvard**.

## ✨ Features

- **Multi-Format Support**: Automatically converts text to APA, IEEE, or Harvard styles.
- **Smart Input**: 
  - Paste text directly into the web interface.
  - Upload existing **DOCX** or **PDF** files for processing.
- **AI-Powered**: Uses GPT-4 to ensure proper headings, margins, font recommendations, and citation styles.
- **Instant Export**: Download your formatted assignment as a ready-to-use **DOCX** file.
- **Professional Tone**: Enhances the academic tone and clarity of your work.

## 🛠️ Tech Stack

- **Frontend**: [Streamlit](https://streamlit.io/)
- **AI Engine**: [OpenAI GPT-4](https://openai.com/)
- **Document Processing**: `python-docx` and `PyPDF2`
- **Language**: Python

## 🚀 Installation

Follow these steps to get FormatFix AI running locally:

### 1. Clone the repository
```bash
git clone https://github.com/your-username/Resumeformatter.git
cd Resumeformatter
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install streamlit openai python-docx PyPDF2
```

### 4. Set up OpenAI API Key
Create a `.streamlit/secrets.toml` file in the project directory and add your OpenAI API key:
```toml
# In .streamlit/secrets.toml
OPENAI_API_KEY = "your-api-key-here"
```
*(Note: Ensure your API key is kept secure and never committed to version control.)*

### 5. Run the application
```bash
streamlit run app.py
```

## 📖 Usage

1. **Choose Input Method**: Select whether you want to paste text or upload a file.
2. **Provide Content**: Paste your text or upload your `.docx`/`.pdf` file.
3. **Select Style**: Pick your desired formatting style (APA, IEEE, or Harvard).
4. **Process**: Click the **✨ Fix & Format** button.
5. **Download**: Once processed, click the download button to grab your formatted `.docx` file.

## ⚠ Disclaimer

This tool is intended to assist with formatting only. Users are responsible for ensuring their work complies with their institution's academic integrity policies.

---
*Created with ❤️ to save you from formatting headaches.*

