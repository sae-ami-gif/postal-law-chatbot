# 📄 우편법 검색 챗봇

이 프로젝트는 우편법 관련 PDF 문서를 검색하고 자연어 질문에 응답하는 Streamlit 기반 챗봇입니다.

## 실행 방법

1. 의존성 설치:
```
pip install -r requirements.txt
```

2. 벡터 인덱스 생성:
```
python build_index.py
```

3. 챗봇 실행:
```
streamlit run app.py
```

## 필요 사항

- OpenAI API 키를 `streamlit` secret에 `OPENAI_API_KEY`로 등록하세요.