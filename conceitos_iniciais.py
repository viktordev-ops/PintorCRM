import streamlit as st
import pandas as pd
import urllib.parse
from datetime import date, timedelta
from pathlib import Path

# =============================
# CONFIGURAÇÕES DO SISTEMA
# =============================

ARQUIVO_DADOS = Path("pintores.csv")

COLUNAS = [
    "nome",
    "telefone",
    "bairro",
    "especialidade",
    "origem_contato",
    "status",
    "autorizou_mensagem",
    "ultimo_contato",
    "proximo_contato",
    "observacoes",
]

STATUS_OPCOES = [
    "Novo",
    "Interessado",
    "Cliente",
    "Inativo",
]

ESPECIALIDADES = [
    "Pintura residencial",
    "Pintura comercial",
    "Textura",
    "Grafiato",
    "Massa corrida",
    "Efeitos decorativos",
    "Outros",
]

ORIGENS = [
    "Balcão da loja",
    "Indicação",
    "WhatsApp",
    "Instagram",
    "Cliente antigo",
    "Visita externa",
    "Outro",
]


# =============================
# FUNÇÕES DE DADOS
# =============================

def carregar_dados():
    """Carrega a base de pintores ou cria uma base vazia."""
    if ARQUIVO_DADOS.exists():
        df = pd.read_csv(ARQUIVO_DADOS, dtype=str).fillna("")
    else:
        df = pd.DataFrame(columns=COLUNAS)
        df.to_csv(ARQUIVO_DADOS, index=False)

    for coluna in COLUNAS:
        if coluna not in df.columns:
            df[coluna] = ""

    return df[COLUNAS]


def salvar_dados(df):
    """Salva a base de pintores no CSV."""
    df.to_csv(ARQUIVO_DADOS, index=False)


def limpar_telefone(telefone):
    """Remove espaços, traços, parênteses e sinais do telefone."""
    apenas_numeros = "".join(caractere for caractere in telefone if caractere.isdigit())

    # Se o usuário digitou DDD + número, adicionamos código do Brasil.
    # Exemplo: 21999999999 vira 5521999999999
    if len(apenas_numeros) in [10, 11]:
        apenas_numeros = "55" + apenas_numeros

    return apenas_numeros


def criar_link_whatsapp(telefone, mensagem):
    """Cria um link do WhatsApp com mensagem preenchida."""
    telefone_limpo = limpar_telefone(telefone)
    mensagem_formatada = urllib.parse.quote(mensagem)
    return f"https://wa.me/{telefone_limpo}?text={mensagem_formatada}"


def gerar_mensagem(nome, tipo_mensagem, observacoes=""):
    """Gera mensagens simples para relacionamento com pintores."""
    primeiro_nome = nome.split()[0] if nome else "amigo"

    if tipo_mensagem == "Pedido de permissão":
        return (
            f"Olá, {primeiro_nome}! Tudo bem? Aqui é da loja de tintas. "
            "Atendemos pintores da região com tintas, massas, ferramentas e condições especiais. "
            "Posso te enviar de vez em quando ofertas, dicas rápidas e novidades por aqui?"
        )

    if tipo_mensagem == "Bom dia / relacionamento":
        return (
            f"Bom dia, {primeiro_nome}! Passando para desejar uma ótima semana de obras por aí. "
            "Se precisar de tinta, massa, rolo, lixa ou alguma orientação para acabamento, me chama por aqui. "
            "Caso não queira mais receber mensagens, é só responder 'sair'."
        )

    if tipo_mensagem == "Oferta leve":
        return (
            f"Olá, {primeiro_nome}! Tudo certo? Hoje estamos com boas condições em produtos para pintura. "
            "Se estiver precisando repor tinta, massa ou ferramentas para alguma obra, posso te passar os detalhes."
        )

    if tipo_mensagem == "Follow-up":
        return (
            f"Olá, {primeiro_nome}! Tudo bem? Passando para saber se você está precisando de algum material "
            "para as próximas obras. Posso te ajudar com tinta, massa, lixa, rolo ou orçamento."
        )

    if tipo_mensagem == "Mensagem personalizada":
        return (
            f"Olá, {primeiro_nome}! Tudo bem? {observacoes}"
        )

    return f"Olá, {primeiro_nome}! Tudo bem?"


def hoje_texto():
    return date.today().isoformat()


# =============================
# INTERFACE DO APP
# =============================

st.set_page_config(
    page_title="PintorCRM",
    page_icon="🎨",
    layout="wide",
)

st.title("🎨 PintorCRM")
st.subheader("Prospecção e relacionamento para lojas de tintas")

st.write(
    "Sistema simples para cadastrar pintores, acompanhar follow-ups "
    "e abrir WhatsApp com mensagens prontas."
)

# Carrega os dados
base = carregar_dados()

menu = st.sidebar.radio(
    "Menu",
    [
        "Dashboard",
        "Cadastrar pintor",
        "Lista de pintores",
        "Follow-ups de hoje",
        "Gerar mensagem",
    ],
)


# =============================
# DASHBOARD
# =============================

if menu == "Dashboard":
    st.header("📊 Dashboard")

    total_pintores = len(base)
    autorizados = len(base[base["autorizou_mensagem"] == "Sim"])
    novos = len(base[base["status"] == "Novo"])
    clientes = len(base[base["status"] == "Cliente"])

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total de pintores", total_pintores)
    col2.metric("Autorizados", autorizados)
    col3.metric("Novos", novos)
    col4.metric("Clientes", clientes)

    st.divider()

    st.subheader("Resumo por status")
    if total_pintores > 0:
        resumo_status = base["status"].value_counts().reset_index()
        resumo_status.columns = ["Status", "Quantidade"]
        st.dataframe(resumo_status, use_container_width=True)
    else:
        st.info("Nenhum pintor cadastrado ainda.")


# =============================
# CADASTRAR PINTOR
# =============================

elif menu == "Cadastrar pintor":
    st.header("➕ Cadastrar pintor")

    with st.form("form_cadastro"):
        nome = st.text_input("Nome do pintor")
        telefone = st.text_input("Telefone com DDD")
        bairro = st.text_input("Bairro")
        especialidade = st.selectbox("Especialidade", ESPECIALIDADES)
        origem = st.selectbox("Origem do contato", ORIGENS)
        status = st.selectbox("Status", STATUS_OPCOES)
        autorizou = st.radio("Autorizou receber mensagens?", ["Não", "Sim"])
        observacoes = st.text_area("Observações")

        proximo_contato = st.date_input(
            "Próximo contato",
            value=date.today() + timedelta(days=2),
        )

        enviar = st.form_submit_button("Salvar cadastro")

    if enviar:
        if not nome or not telefone:
            st.error("Nome e telefone são obrigatórios.")
        else:
            novo_registro = {
                "nome": nome,
                "telefone": telefone,
                "bairro": bairro,
                "especialidade": especialidade,
                "origem_contato": origem,
                "status": status,
                "autorizou_mensagem": autorizou,
                "ultimo_contato": "",
                "proximo_contato": proximo_contato.isoformat(),
                "observacoes": observacoes,
            }

            base = pd.concat([base, pd.DataFrame([novo_registro])], ignore_index=True)
            salvar_dados(base)
            st.success("Pintor cadastrado com sucesso!")


# =============================
# LISTA DE PINTORES
# =============================

elif menu == "Lista de pintores":
    st.header("📋 Lista de pintores")

    if len(base) == 0:
        st.info("Nenhum pintor cadastrado ainda.")
    else:
        col1, col2, col3 = st.columns(3)

        filtro_status = col1.selectbox("Filtrar por status", ["Todos"] + STATUS_OPCOES)
        filtro_autorizacao = col2.selectbox("Filtrar por autorização", ["Todos", "Sim", "Não"])
        busca_nome = col3.text_input("Buscar por nome")

        filtrada = base.copy()

        if filtro_status != "Todos":
            filtrada = filtrada[filtrada["status"] == filtro_status]

        if filtro_autorizacao != "Todos":
            filtrada = filtrada[filtrada["autorizou_mensagem"] == filtro_autorizacao]

        if busca_nome:
            filtrada = filtrada[
                filtrada["nome"].str.contains(busca_nome, case=False, na=False)
            ]

        st.dataframe(filtrada, use_container_width=True)

        st.download_button(
            "Baixar lista em CSV",
            data=filtrada.to_csv(index=False).encode("utf-8"),
            file_name="pintores_filtrados.csv",
            mime="text/csv",
        )


# =============================
# FOLLOW-UPS DE HOJE
# =============================

elif menu == "Follow-ups de hoje":
    st.header("📅 Follow-ups de hoje")

    if len(base) == 0:
        st.info("Nenhum pintor cadastrado ainda.")
    else:
        data_hoje = date.today().isoformat()
        followups = base[
            (base["proximo_contato"] <= data_hoje)
            & (base["autorizou_mensagem"] == "Sim")
        ]

        if len(followups) == 0:
            st.success("Nenhum follow-up pendente para hoje.")
        else:
            st.warning(f"Você tem {len(followups)} follow-up(s) para fazer hoje.")

            for indice, linha in followups.iterrows():
                with st.expander(f"{linha['nome']} - {linha['bairro']}"):
                    st.write(f"Telefone: {linha['telefone']}")
                    st.write(f"Especialidade: {linha['especialidade']}")
                    st.write(f"Status: {linha['status']}")
                    st.write(f"Observações: {linha['observacoes']}")

                    tipo = st.selectbox(
                        "Tipo de mensagem",
                        [
                            "Bom dia / relacionamento",
                            "Oferta leve",
                            "Follow-up",
                        ],
                        key=f"tipo_{indice}",
                    )

                    mensagem = gerar_mensagem(linha["nome"], tipo, linha["observacoes"])
                    st.text_area("Mensagem", mensagem, key=f"msg_{indice}")

                    link = criar_link_whatsapp(linha["telefone"], mensagem)
                    st.link_button("Abrir WhatsApp", link)


# =============================
# GERAR MENSAGEM
# =============================

elif menu == "Gerar mensagem":
    st.header("💬 Gerar mensagem")

    if len(base) == 0:
        st.info("Cadastre pelo menos um pintor primeiro.")
    else:
        nomes = base["nome"].tolist()
        nome_escolhido = st.selectbox("Escolha um pintor", nomes)

        pintor = base[base["nome"] == nome_escolhido].iloc[0]

        st.write(f"Telefone: {pintor['telefone']}")
        st.write(f"Bairro: {pintor['bairro']}")
        st.write(f"Status: {pintor['status']}")
        st.write(f"Autorizou mensagens: {pintor['autorizou_mensagem']}")

        tipo_mensagem = st.selectbox(
            "Tipo de mensagem",
            [
                "Pedido de permissão",
                "Bom dia / relacionamento",
                "Oferta leve",
                "Follow-up",
                "Mensagem personalizada",
            ],
        )

        observacoes_customizadas = st.text_area(
            "Observação para mensagem personalizada",
            value=pintor["observacoes"],
        )

        mensagem = gerar_mensagem(
            pintor["nome"],
            tipo_mensagem,
            observacoes_customizadas,
        )

        mensagem_editada = st.text_area("Mensagem gerada", mensagem, height=160)

        link = criar_link_whatsapp(pintor["telefone"], mensagem_editada)
        st.link_button("Abrir WhatsApp com mensagem", link)

        st.info(
            "Dica: revise a mensagem antes de enviar. Isso evita mensagens frias demais "
            "e reduz risco de bloqueio ou reclamação."
        )
