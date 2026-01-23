import streamlit as st
from streamlit_option_menu import option_menu
from google.cloud import firestore
from google.oauth2 import service_account


st.title("Mulheres e Jogos")
st.markdown("**Para acessar o contéudo, clique no menu de navegação na lateral.**")
# Firebase
creds = service_account.Credentials.from_service_account_info(st.secrets["firebase"])
db = firestore.Client(credentials=creds)


if "logado" not in st.session_state:
    st.session_state["logado"] = False
    st.session_state["usuario"] = None

optionMenu = option_menu(
    menu_title="Login/Cadastro",
    options=["Logar", "Cadastrar"],
    icons=["star", "moon"],
    menu_icon=["sun"],
    default_index=0
)

if optionMenu == "Logar":
    st.subheader("Login")
    apelido = st.text_input("Apelido")
    senha = st.text_input("Senha", type="password")

    if st.button("Entrar"):
        doc = db.collection("usuarios").document(apelido).get()
        
        if doc.exists and doc.to_dict()["senha"] == senha:
            st.session_state["logado"] = True
            st.session_state["usuario"] = apelido
            st.success("Login realizado!")
            st.rerun()
        else:
            st.error("Usuário ou senha inválidos")

if optionMenu == "Cadastrar":
    st.subheader("Cadastro")
    with st.form("formCadastro"):
        nome = st.text_input("Nome")
        apelido_cad = st.text_input("Apelido")
        idade = st.number_input("Idade", min_value=8, max_value=100)
        senha_cad = st.text_input("Senha", type="password")
        btn = st.form_submit_button("Cadastrar")

        if btn:
            db.collection("usuarios").document(apelido_cad).set({
                "nome": nome,
                "apelido": apelido_cad,
                "idade": idade,
                "senha": senha_cad
            })
            st.success("Usuário criado!")
