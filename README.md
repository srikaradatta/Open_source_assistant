# 🤖 Qwen2.5 Streamlit Personal Assistant

A modern, conversational web-based chatbot interface built with **Streamlit**, powered by the **Qwen/Qwen2.5-72B-Instruct** model via **LangChain** and **Hugging Face Endpoint**. 

This application maintains chat history statefully during the user session, providing a smooth, ChatGPT-like conversational experience directly in your web browser.

---

## 🚀 Features

* **Stateful Memory:** Leverages Streamlit's `session_state` to retain full conversational context across browser refreshes and reruns.
* **Optimal Performance:** Employs `@st.cache_resource` to initialize the Hugging Face Pipeline exactly once, ensuring instant response routing without reconnect overhead.
* **Asynchronous UX:** Beautifully natively styled using Streamlit's `chat_message` blocks and a real-time thinking indicator (`st.spinner`).
* **Secure Token Handling:** Seamless integration with `python-dotenv` to safeguard API keys locally.

---

## 📂 Project Structure

Ensure your local project workspace is organized as follows:

```text
qwen-chatbot/
├── .env                # Secret file containing your API token (Do NOT commit to git)
├── app.py              # Main Streamlit application file
└── requirements.txt    # Application dependencies