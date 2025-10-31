import os
import streamlit as st

_db_connection = None

def get_db_connection():
    global _db_connection
    
    try:
        import psycopg2
        if 'DATABASE_URL' not in os.environ:
            return None
        
        if _db_connection is not None:
            try:
                if _db_connection.closed:
                    _db_connection = None
                else:
                    cur = _db_connection.cursor()
                    cur.execute("SELECT 1")
                    cur.close()
                    return _db_connection
            except (psycopg2.InterfaceError, psycopg2.OperationalError):
                _db_connection = None
        
        _db_connection = psycopg2.connect(os.environ['DATABASE_URL'])
        return _db_connection
    except Exception:
        _db_connection = None
        return None

def _ensure_session_state():
    if 'favorites' not in st.session_state:
        st.session_state.favorites = []
    if 'db_unavailable_warned' not in st.session_state:
        st.session_state.db_unavailable_warned = False

def _show_db_warning(message):
    if not st.session_state.db_unavailable_warned:
        st.warning(message)
        st.session_state.db_unavailable_warned = True

def add_favorite(item_type, item_name):
    global _db_connection
    _ensure_session_state()
    
    if 'DATABASE_URL' in os.environ:
        try:
            conn = get_db_connection()
            if conn:
                cur = conn.cursor()
                cur.execute(
                    "INSERT INTO favorites (user_id, item_type, item_name) VALUES (%s, %s, %s) ON CONFLICT DO NOTHING",
                    ('default_user', item_type, item_name)
                )
                conn.commit()
                cur.close()
            else:
                _show_db_warning("⚠️ Database temporarily unavailable. Favorites will be saved for this session only.")
        except Exception:
            _db_connection = None
            _show_db_warning("⚠️ Database temporarily unavailable. Favorites will be saved for this session only.")
    
    if (item_type, item_name) not in st.session_state.favorites:
        st.session_state.favorites.append((item_type, item_name))
    return True

def remove_favorite(item_type, item_name):
    global _db_connection
    _ensure_session_state()
    
    if 'DATABASE_URL' in os.environ:
        try:
            conn = get_db_connection()
            if conn:
                cur = conn.cursor()
                cur.execute(
                    "DELETE FROM favorites WHERE user_id = %s AND item_type = %s AND item_name = %s",
                    ('default_user', item_type, item_name)
                )
                conn.commit()
                cur.close()
            else:
                _show_db_warning("⚠️ Database temporarily unavailable. Favorites will be saved for this session only.")
        except Exception:
            _db_connection = None
            _show_db_warning("⚠️ Database temporarily unavailable. Favorites will be saved for this session only.")
    
    if (item_type, item_name) in st.session_state.favorites:
        st.session_state.favorites.remove((item_type, item_name))
    return True

def get_favorites(item_type=None):
    global _db_connection
    _ensure_session_state()
    
    if 'DATABASE_URL' in os.environ:
        try:
            conn = get_db_connection()
            if conn:
                cur = conn.cursor()
                cur.execute(
                    "SELECT item_type, item_name FROM favorites WHERE user_id = %s",
                    ('default_user',)
                )
                all_results = cur.fetchall()
                cur.close()
                
                st.session_state.favorites = all_results
                
                if item_type:
                    return [(name,) for t, name in all_results if t == item_type]
                return all_results
            else:
                _show_db_warning("⚠️ Database temporarily unavailable. Showing favorites from this session only.")
        except Exception:
            _db_connection = None
            _show_db_warning("⚠️ Database temporarily unavailable. Showing favorites from this session only.")
    
    if item_type:
        return [(name,) for t, name in st.session_state.favorites if t == item_type]
    return st.session_state.favorites

def is_favorite(item_type, item_name):
    favorites = get_favorites(item_type)
    return any(fav[0] == item_name for fav in favorites)
