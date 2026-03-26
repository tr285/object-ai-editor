from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.llms import Ollama
from langchain.prompts import PromptTemplate

# Knowledge base
documents = [
    "red means change object color to red",
    "blue means change object color to blue",
    "green means change object color to green",
    "bright means increase brightness",
    "dark means decrease brightness",
    "metallic means shiny surface"
]

# Embeddings
embeddings = HuggingFaceEmbeddings()

# Vector DB
db = FAISS.from_texts(documents, embeddings)

# 🔥 LOCAL LLM
llm = Ollama(model="mistral")

# Prompt
prompt = PromptTemplate(
    input_variables=["context", "query"],
    template="""
You are an AI that converts commands into JSON.

Rules:
- Only return valid JSON
- Do not explain anything
- Output format:
  {
    "color": "...",
    "brightness": "...",
    "material": "..."
  }

Context:
{context}

Command:
{query}

JSON:
"""
)

def interpret_command(query):
    docs = db.similarity_search(query)
    context = " ".join([d.page_content for d in docs])

    final_prompt = prompt.format(context=context, query=query)

    response = llm.invoke(final_prompt)

    return response