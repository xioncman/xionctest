import streamlit as st
import json
import os
from datetime import datetime
import hashlib

st.set_page_config(page_title="Xionc page", page_icon="🦆")

st.title("Hehehehehehe")

st.link_button("Youtubik", "https://www.youtube.com/@Xionc0")
st.link_button("Itch", "https://iskanv.itch.io/")

def load_comments():
    if os.path.exists("comments.json"):
        try:
            with open("comments.json", "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []
    return []

def save_comments(comments):
    with open("comments.json", "w", encoding="utf-8") as f:
        json.dump(comments, f, ensure_ascii=False, indent=2)

def get_user_hash():
    session_id = st.session_state.get('session_id', '')
    if not session_id:
        import secrets
        session_id = secrets.token_hex(16)
        st.session_state['session_id'] = session_id
    
    return hashlib.md5(session_id.encode()).hexdigest()[:10]

def add_comment(name, text):
    comments = load_comments()
    
    max_id = max([c.get('id', 0) for c in comments] + [0])
    
    new_comment = {
        'id': max_id + 1,
        'name': name,
        'text': text,
        'timestamp': datetime.now().isoformat(),
        'user_hash': get_user_hash()
    }
    
    comments.append(new_comment)
    save_comments(comments)
    return True

def delete_comment(comment_id):
    comments = load_comments()
    user_hash = get_user_hash()
    
    for i, comment in enumerate(comments):
        if comment['id'] == comment_id and comment['user_hash'] == user_hash:
            comments.pop(i)
            save_comments(comments)
            return True
    return False

def format_timestamp(timestamp_str):
    try:
        dt = datetime.fromisoformat(timestamp_str)
        return dt.strftime("%d.%m.%Y %H:%M")
    except:
        return timestamp_str

st.markdown("---")
st.header("Tablica")

with st.expander("Napisz", expanded=False):
    with st.form("comment_form"):
        name = st.text_input("Nazwa:", max_chars=100)
        text = st.text_area("Tekst:", max_chars=1000, height=100)
        submitted = st.form_submit_button("Wyślij", use_container_width=True)
        
        if submitted:
            if name.strip() and text.strip():
                if add_comment(name.strip(), text.strip()):
                    st.success("Eyyyy")
                    st.rerun()
            else:
                st.error("Wypełnij wszystkie pola!")

comments = load_comments()
user_hash = get_user_hash()

if comments:
    comments_sorted = sorted(comments, key=lambda x: x.get('timestamp', ''), reverse=True)
    
    for comment in comments_sorted:
        with st.container():
            col1, col2 = st.columns([4, 1])
            
            with col1:
                st.markdown(f"**{comment['name']}** • {format_timestamp(comment.get('timestamp', ''))}")
                st.markdown(comment['text'])
            
            with col2:
                if comment.get('user_hash') == user_hash:
                    if st.button("🗑️", key=f"del_{comment['id']}"):
                        if delete_comment(comment['id']):
                            st.success("Gone.")
                            st.rerun()
                        else:
                            st.error("Ups nie pykło")
            
            st.markdown("---")
