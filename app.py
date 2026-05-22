import os
import streamlit as st
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_core.prompts import ChatPromptTemplate

# --- Streamlit App Configuration ---
st.set_page_config(page_title="Qwen2.5 Chatbot", page_icon="🤖")
st.title("🤖 Qwen2.5 Personal Assistant")

@st.cache_resource
def init_chat_chain():
    # Hugging Face Spaces expose secrets as 'HF_TOKEN' or 'HUGGINGFACEHUB_API_TOKEN'
    hf_token = os.environ.get("HF_TOKEN") or os.environ.get("HUGGINGFACEHUB_API_TOKEN")
    
    if not hf_token:
        st.error("Missing Hugging Face API Token. Please add HF_TOKEN to your Space Repository Secrets.")
        st.stop()
        
    model_id = "Qwen/Qwen2.5-72B-Instruct"
    llm = HuggingFaceEndpoint(
        repo_id=model_id,
        task="conversational",  
        max_new_tokens=512,
        temperature=0.7,
        do_sample=True,
        huggingfacehub_api_token=hf_token
    )
    
    chat_model = ChatHuggingFace(llm=llm)
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant."),
        ("human", "{input}")
    ])
    return prompt | chat_model

# Build the pipeline once
chain = init_chat_chain()

# --- Manage Chat History in Session State ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- Handle User Input & Response Generation ---
if user_input := st.chat_input("How can I help you today?"):
    
    # 1. Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": user_input})

    # 2. Generate and display assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Invoke the LangChain pipeline
                response = chain.invoke({"input": user_input})
                response_text = response.content.strip()
                
                st.markdown(response_text)
                
                # Add assistant response to history
                st.session_state.messages.append({"role": "assistant", "content": response_text})
                
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")