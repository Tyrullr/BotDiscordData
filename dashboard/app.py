import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Discord Data Dashboard", layout="wide")
st.title("Tableau de Bord : Statistiques du Serveur Discord")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "discord_stats.db")

@st.cache_data
def load_data(query):
    if not os.path.exists(DB_PATH):
        return pd.DataFrame()
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

query_voice = """
    SELECT voice_sessions.*, members.username 
    FROM voice_sessions 
    LEFT JOIN members ON voice_sessions.user_id = members.user_id
    WHERE leave_time IS NOT NULL
"""
df_voice = load_data(query_voice)

query_members = "SELECT * FROM members WHERE join_date IS NOT NULL"
df_members = load_data(query_members)

query = """
    SELECT messages.*, members.username 
    FROM messages 
    LEFT JOIN members ON messages.user_id = members.user_id
"""
df_messages = load_data(query)

if not df_messages.empty:

    df_messages['timestamp'] = pd.to_datetime(df_messages['timestamp'])
    df_messages['date'] = df_messages['timestamp'].dt.date
    df_messages['hour'] = df_messages['timestamp'].dt.hour
    df_messages['user_id'] = df_messages['user_id'].astype(str)

    st.header("1. Vue Globale")
    col1, col2 = st.columns(2)
    col1.metric("Total des messages envoyes", len(df_messages))
    col2.metric("Membres actifs (Texte)", df_messages['user_id'].nunique())
    
    st.markdown("---")

    st.header("2. Analyse de l'activite")
    
    col_g1, col_g2 = st.columns(2)

    with col_g1:
        st.subheader("Croissance de l'activite")
        msg_per_day = df_messages.groupby('date').size().reset_index(name='count')
        msg_per_day['date'] = msg_per_day['date'].astype(str) 
        
        fig_time = px.line(msg_per_day, x='date', y='count', title="Nombre de messages par jour", markers=True)
        fig_time.update_traces(line_color='#5865F2') 
        
        fig_time.update_yaxes(dtick=1)
        st.plotly_chart(fig_time, use_container_width=True)

    with col_g2:
        st.subheader("Heures de pointe")
        msg_per_hour = df_messages.groupby('hour').size().reset_index(name='count')
        fig_hours = px.bar(msg_per_hour, x='hour', y='count', title="Volume de messages selon l'heure de la journee")
        fig_hours.update_traces(marker_color='#EB459E')
        
        fig_hours.update_xaxes(dtick=1)
        fig_hours.update_yaxes(dtick=1)
        st.plotly_chart(fig_hours, use_container_width=True)

    st.markdown("---")

    st.header("3. Classements (Leaderboard)")
    
    st.subheader("Les plus bavards (Texte)")
    
    top_users = df_messages.groupby('username').size().reset_index(name='count').sort_values(by='count', ascending=False).head(10)
    fig_users = px.bar(top_users, x='username', y='count', title="Top 10 des membres", text='count')
    fig_users.update_traces(marker_color='#FEE75C')
    st.plotly_chart(fig_users, use_container_width=True)
    
    
    st.header("4. Activite Vocale")

    if not df_voice.empty:
        df_voice['join_time'] = pd.to_datetime(df_voice['join_time'])
        df_voice['leave_time'] = pd.to_datetime(df_voice['leave_time'])
                
        df_voice['duration_minutes'] = (df_voice['leave_time'] - df_voice['join_time']).dt.total_seconds() / 60
        
        top_voice = df_voice.groupby('username')['duration_minutes'].sum().reset_index()
        top_voice = top_voice.sort_values(by='duration_minutes', ascending=False).head(10)
        
        top_voice['duration_minutes'] = top_voice['duration_minutes'].round(1)

        fig_voice = px.bar(top_voice, x='username', y='duration_minutes', title="Top 10 : Temps passe en vocal (Minutes)", text='duration_minutes')
        fig_voice.update_traces(marker_color='#43B581')
        st.plotly_chart(fig_voice, use_container_width=True)
    else:
        st.info("Aucune donnee vocale complete. Il faut qu'un membre se connecte puis se deconnecte pour valider une session.")

    st.markdown("---")

    st.header("5. Croissance du Serveur")

    if not df_members.empty:
        df_members['join_date'] = pd.to_datetime(df_members['join_date'])
        df_members['date_only'] = df_members['join_date'].dt.date.astype(str)
        
        growth = df_members.groupby('date_only').size().reset_index(name='new_members')
        
        growth['total_members'] = growth['new_members'].cumsum()
        
        fig_growth = px.line(growth, x='date_only', y='total_members', title="Evolution du nombre total de membres", markers=True)
        fig_growth.update_traces(line_color='#FAA61A')
        fig_growth.update_yaxes(dtick=1)
        st.plotly_chart(fig_growth, use_container_width=True)
    else:
        st.info("Aucune donnee d'arrivee de membre pour le moment.")
        
else:
    st.warning("En attente de donnees... Va envoyer quelques messages sur Discord !")