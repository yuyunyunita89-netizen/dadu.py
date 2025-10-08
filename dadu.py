import streamlit as st
import random

st.title("🎲 Game Ludo Sederhana")

# ===== Inisialisasi =====
if 'posisi1' not in st.session_state:
    st.session_state.posisi1 = 0
if 'posisi2' not in st.session_state:
    st.session_state.posisi2 = 0
if 'giliran' not in st.session_state:
    st.session_state.giliran = 1
if 'game_over' not in st.session_state:
    st.session_state.game_over = False

finish = 30

# ===== Fungsi lempar dadu =====
def lempar_dadu():
    if st.session_state.game_over:
        st.warning("Game selesai! Tekan Reset untuk mulai ulang.")
        return
    
    dadu = random.randint(1,6)
    st.write(f"Pemain {st.session_state.giliran} mendapatkan angka: {dadu}")
    
    # Update posisi
    if st.session_state.giliran == 1:
        st.session_state.posisi_
