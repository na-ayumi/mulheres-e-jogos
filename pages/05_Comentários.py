import streamlit as st
from google.cloud import firestore
from google.oauth2 import service_account



creds = service_account.Credentials.from_service_account_info(st.secrets["firebase"])
db = firestore.Client(credentials=creds)

st.title("Comentários")
st.markdown("Este espaço foi criado para que você possa compartilhar **relatos, opiniões e recomendações sobre jogos, experiências e vivências dentro do universo gamer.** " \
"Aqui, cada comentário contribui para a construção de um ambiente mais diverso, respeitoso e representativo, onde diferentes vozes podem ser ouvidas.")

if "logado" not in st.session_state or not st.session_state["logado"]:
    st.error("Você precisa estar logado para acessar esta página.")

comentario = st.text_area("Escreva seu comentário")

if st.button("Publicar"):
    db.collection("comentarios").add({
        "usuario": st.session_state["usuario"],
        "texto": comentario
    })
    st.success("Comentário publicado!")
    st.rerun()

comentarios = db.collection("comentarios").stream()

for c in comentarios:
    dados = c.to_dict()
    st.write(f"**{dados['usuario']}**: {dados['texto']}")

    # Só permite editar/deletar se for o dono
    if dados["usuario"] == st.session_state["usuario"]:
        if st.button("Deletar", key=f"del_{c.id}"):
            db.collection("comentarios").document(c.id).delete()
            st.rerun()
