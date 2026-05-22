import streamlit as st
import json

# --- CONFIGURAZIONE ---
PASSWORD_ADMIN = "valledeire"

# Inizializzazione stato
if 'menu' not in st.session_state:
    st.session_state.menu = {"Lumache in umido": 12.0, "Lumache fritte": 10.0}
if 'admin' not in st.session_state:
    st.session_state.admin = False

st.title("🐌 Sagra della Lumaca")
st.subheader("S.M.S. Fratellanza Segnese | 22-24 Maggio 2026")

# --- LOGIN ADMIN ---
with st.sidebar:
    if not st.session_state.admin:
        pwd = st.text_input("Password Admin", type="password")
        if st.button("Login"):
            if pwd == PASSWORD_ADMIN:
                st.session_state.admin = True
                st.rerun()
    else:
        st.success("Admin Loggato")
        if st.button("Logout"):
            st.session_state.admin = False
            st.rerun()

# --- AREA ADMIN (Modifica Menù) ---
if st.session_state.admin:
    st.divider()
    st.header("⚙️ Area Admin - Modifica Menù")
    nuovo_piatto = st.text_input("Nome Piatto")
    prezzo_piatto = st.number_input("Prezzo (€)", min_value=0.0)
    if st.button("Aggiungi/Aggiorna Piatto"):
        st.session_state.menu[nuovo_piatto] = prezzo_piatto
        st.rerun()

# --- AREA UTENTE (Prenotazione) ---
st.divider()
st.header("🍽️ Prenota il tuo tavolo")
scelte = {}
for piatto, prezzo in st.session_state.menu.items():
    scelte[piatto] = st.number_input(f"{piatto} (€{prezzo:.2f})", min_value=0, step=1)

nome = st.text_input("Nome e Cognome")
pagamento = st.selectbox("Metodo di Pagamento", ["PayPal", "Bonifico Istantaneo"])
file_ricevuta = st.file_uploader("Allega ricevuta di pagamento (PDF/JPG)", type=['pdf', 'jpg', 'png'])

if st.button("Invia Prenotazione"):
    if nome and file_ricevuta:
        st.balloons()
        st.success(f"Grazie {nome}! Prenotazione inviata con successo.")
    else:
        st.error("Per favore, inserisci il nome e allega la ricevuta.")
