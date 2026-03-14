import pandas as pd
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document


def load_vector_db():

    df = pd.read_csv("dataset.csv")

    docs = []

    for _, row in df.iterrows():

        text = f"""
        Food: {row['food']}
        Category: {row['category']}
        Sugar: {row['sugar']}
        Protein: {row['protein']}
        Fiber: {row['fiber']}
        Fat: {row['fat']}
        Low Price Alternative: {row['low_price_alt']}
        High Price Alternative: {row['high_price_alt']}
        """

        docs.append(Document(page_content=text))

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_db = FAISS.from_documents(docs, embeddings)

    return vector_db