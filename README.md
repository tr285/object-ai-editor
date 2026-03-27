# AI Object Detection & Customization System

An AI-powered system that detects real-world objects using computer vision and allows users to modify them using natural language commands powered by a RAG pipeline and local LLM.

## 🔥 Features

- 📸 Camera-based object capture
- 🧠 Object detection using YOLOv8
- ✂️ Object extraction (cropping)
- 💬 Natural language commands
- 🧠 RAG pipeline (LangChain + FAISS)
- 🤖 Local LLM (Ollama + Mistral)
- 🎨 Image customization (color, brightness)

## 🏗️ Tech Stack

- Python, FastAPI
- OpenCV
- YOLOv8
- LangChain + FAISS
- Ollama (Local LLM)
- HTML + JS frontend

## 🚀 How to Run

```bash
pip install -r requirements.txt
ollama serve
ollama pull mistral
uvicorn backend.main:app --reload
python3 -m http.server 5500