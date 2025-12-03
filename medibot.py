import os
from pypdf import PdfReader
import streamlit as st
from groq import Groq

GROQ_API_KEY = '' #Enter key here

DATA_PATH= '' #Enter file path here
@st.cache_resource

def groq_llm(prompt: str) -> str:
    client=Groq(api_key=GROQ_API_KEY)
    completion = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system",
             "content": "You are a helpful assistant that answers ONLY using the provided excerpt. "},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_completion_tokens=1024,
        top_p=1,
        reasoning_effort="medium",
        stream=False
    )
    return completion.choices[0].message.content
def load_pdf_files(data):
    reader=PdfReader(data)
    page=reader.pages[0]
    documents=page.extract_text()
    return documents
documents=load_pdf_files(data=DATA_PATH)

def main():
    st.title('Ask chatbot')
    if 'messages' not in st.session_state:
        st.session_state.messages=[]
    for message in st.session_state.messages:
        st.chat_message(message, ['role']).markdown(message['content'])
    prompt=st.chat_input('Ask your prompt here:')
    if prompt:
        st.chat_message('user').markdown(prompt)
        st.session_state.messages.append({'role':'user', 'content':prompt})
        full_prompt=f'''
Use the pieces of information provided in the context only, to answer the users' question. If you do not know the answer, respond adequetly. 
Context:

{documents}

Question:
{prompt}'''
        ans=groq_llm(full_prompt)
        st.chat_message('assistant').markdown(ans)
        st.session_state.messages.append({'role':'assistant', 'content':ans})
    
if __name__ == '__main__':
    main()