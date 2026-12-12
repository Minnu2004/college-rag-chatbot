
import os
import streamlit as st
import pandas as pd
import chromadb

from dotenv import load_dotenv
from groq import Groq
from sentence_transformers import SentenceTransformer

load_dotenv()

st.set_page_config(
    page_title="College FAQ Chatbot",
    page_icon="🎓"
)

st.title("College FAQ Chatbot 🎓")
st.write("Ask questions about college information.")

FALLBACK = "I could not find this information in the provided dataset."

@st.cache_resource
def load_data():
    df = pd.read_csv("data/college_faq.csv")

    df = df.dropna(subset=["question", "answer"])

    model = SentenceTransformer("all-MiniLM-L6-v2")

    client = chromadb.PersistentClient(path="chroma_db")

    collection = client.get_or_create_collection(
        name="college_faq",
        metadata={"hnsw:space": "cosine"}
    )

    if collection.count() == 0:
        documents = (
            "Question: " + df["question"].astype(str)
            + "\nAnswer: " + df["answer"].astype(str)
        ).tolist()

        embeddings = model.encode(documents).tolist()

        collection.add(
            documents=documents,
            embeddings=embeddings,
            ids=[str(i) for i in range(len(documents))]
        )

    return model, collection


try:
    model, collection = load_data()
    st.success("College dataset loaded successfully!")

except Exception as e:
    st.error(f"Dataset loading error: {e}")
    st.stop()


api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Groq API key not found. Please check your .env file.")
    st.stop()

groq_client = Groq(api_key=api_key)

question = st.text_input("Enter your question:")

if st.button("Ask"):
    if question.strip():

        with st.spinner("Searching the college dataset..."):

            query_embedding = model.encode([question]).tolist()

            results = collection.query(
                query_embeddings=query_embedding,
                n_results=2
            )

            documents = results["documents"][0]
            distances = results["distances"][0]

            if not documents or distances[0] > 0.55:
                st.warning(FALLBACK)

            else:
                context = "\n\n".join(documents)

                try:
                    response = groq_client.chat.completions.create(
                        model="openai/gpt-oss-20b",
                        messages=[
                            {
                                "role": "system",
                                "content": (
                                    "You are a college FAQ assistant. "
                                    "Answer only using the supplied dataset context. "
                                    "Do not add outside facts or guess. "
                                    "If the context does not contain the answer, "
                                    f"reply exactly: {FALLBACK}"
                                )
                            },
                            {
                                "role": "user",
                                "content": (
                                    f"Dataset context:\n{context}\n\n"
                                    f"Question: {question}"
                                )
                            }
                        ],
                        temperature=0.2,
                        max_completion_tokens=300
                    )

                    answer = response.choices[0].message.content

                    st.subheader("Answer")
                    st.write(answer)

                    st.caption("Source: College FAQ dataset")

                except Exception as e:
                    st.error(f"Groq API error: {e}")
