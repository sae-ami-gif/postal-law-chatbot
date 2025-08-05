
import streamlit as st
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA

st.title("📄 우편법 검색 챗봇")

openai_api_key = st.secrets["OPENAI_API_KEY"]

embedding = OpenAIEmbeddings(model="text-embedding-3-small", api_key=openai_api_key)
vectordb = FAISS.load_local("우편_vector_db", embedding)

llm = ChatOpenAI(model_name="gpt-4", temperature=0, api_key=openai_api_key)
qa = RetrievalQA.from_chain_type(llm=llm, retriever=vectordb.as_retriever(search_kwargs={"k": 3}))

query = st.text_input("궁금한 내용을 입력하세요 👇")
if query:
    with st.spinner("검색 중..."):
        result = qa.run(query)
        st.success(result)
