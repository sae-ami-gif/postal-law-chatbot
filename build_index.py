
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS
import os

doc_dir = "documents"
all_docs = []

for file in os.listdir(doc_dir):
    if file.endswith(".pdf"):
        loader = PyPDFLoader(os.path.join(doc_dir, file))
        all_docs.extend(loader.load())

splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
docs = splitter.split_documents(all_docs)

embedding = OpenAIEmbeddings(model="text-embedding-3-small", api_key="your-api-key")
db = FAISS.from_documents(docs, embedding)
db.save_local("우편_vector_db")
