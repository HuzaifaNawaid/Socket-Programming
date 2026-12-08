import streamlit as st
from client import send_message
from server import MENU

st.set_page_config(page_title='Coffee Corner', page_icon='☕', layout='centered')
st.title('☕ Coffee Corner')
st.caption('Coffee Ordering Chatbot using TCP Socket Programming')

with st.sidebar:
    st.header('Coffee Menu')
    st.table({'Coffee': [name.title() for name in MENU], 'Price (Rs.)': list(MENU.values())})
    st.divider()
    st.subheader('How to Order')
    st.code('menu\norder latte 2\norder mocha 1', language='text')
    st.info('TCP Server Port: 8888')
    if st.button('Clear Chat'):
        st.session_state.pop('messages', None)
        st.rerun()

if 'messages' not in st.session_state:
    st.session_state.messages = [{'role': 'assistant', 'content': "Welcome to Coffee Corner! ☕\n\nType 'menu' to view available coffees or 'order latte 2' to place an order."}]

for message in st.session_state.messages:
    with st.chat_message(message['role']):
        st.text(message['content'])

if prompt := st.chat_input('Type your message...', max_chars=500):
    if prompt.strip():
        st.session_state.messages.append({'role': 'user', 'content': prompt})
        with st.chat_message('user'):
            st.write(prompt)
        with st.chat_message('assistant'):
            with st.spinner('Processing your request...'):
                response = send_message(prompt)
            st.text(response)
        st.session_state.messages.append({'role': 'assistant', 'content': response})
