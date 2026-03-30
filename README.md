# 📄 AI Resume Screening System

An AI-powered web application that analyzes and ranks resumes based on their relevance to a given job description using Natural Language Processing (NLP).

---

## 🚀 Features

- 📂 Upload multiple resume PDFs  
- 📄 Automatic text extraction from resumes  
- 🧠 NLP-based resume matching  
- 📊 Candidate ranking with match scores  
- 🎯 Clean and interactive UI using Streamlit  

---

## 🧠 How It Works

1. User enters a job description  
2. Uploads multiple resumes (PDF format)  
3. System extracts text from resumes  
4. Applies **TF-IDF Vectorization**  
5. Calculates similarity using **Cosine Similarity**  
6. Displays ranked candidates with match percentage  

---

## 🛠 Tech Stack

- Python  
- Streamlit  
- Scikit-learn  
- PyPDF2  
- NLP (TF-IDF, Cosine Similarity)  

---

## 📸 Screenshots


<img width="950" height="401" alt="image" src="https://github.com/user-attachments/assets/d0edfb6c-cda1-4603-936d-b9ebdf8892af" />
<img width="955" height="447" alt="image" src="https://github.com/user-attachments/assets/34d71295-9c35-4c34-ad6e-d249e48833db" />
<img width="959" height="448" alt="image" src="https://github.com/user-attachments/assets/a79fe294-49ab-4997-b6c8-d75b96190920" />




---

## 📌 Use Case

This project helps recruiters and hiring teams quickly shortlist candidates based on how well their resumes match the job requirements.

---

## 💼 Project Highlights

- Built an end-to-end AI application  
- Integrated Machine Learning with UI  
- Implemented real-world hiring use case  
- Designed for scalability and usability  

---

## 🔗 Live Demo

https://resume-screening-ai-yash.streamlit.app

---

## ⚙️ Installation & Run Locally

```bash
git clone https://github.com/your-username/resume-screening-ai
cd resume-screening-ai
pip install -r requirements.txt
streamlit run app.py
