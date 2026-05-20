# PintorCRM

App Streamlit para cadastro e follow-up de pintores.

## Como usar localmente

1. Ative o ambiente virtual:

```bash
cd "/home/victordev/Documentos/Aprendendo Python"
source .venv/bin/activate
```

2. Instale as dependências (se ainda não instalou):

```bash
pip install -r requirements.txt
```

3. Execute o app:

```bash
streamlit run conceitos_iniciais.py
```

4. Abra o endereço exibido no terminal.

## Como hospedar no Streamlit Cloud

1. Crie um repositório no GitHub e suba estes arquivos:
   - `conceitos_iniciais.py`
   - `requirements.txt`
   - `README.md`
   - `.gitignore`

2. Acesse [Streamlit Community Cloud](https://streamlit.io/cloud).
3. Conecte o repositório GitHub.
4. Configure o app com:
   - **Main file**: `conceitos_iniciais.py`
   - **Command (opcional)**: `streamlit run conceitos_iniciais.py`

O Streamlit Cloud irá gerar uma URL pública que você poderá acessar do PC da empresa.

## Observações importantes

- O app grava os dados em `pintores.csv` no próprio diretório.
- Em hospedagem em nuvem, arquivos locais podem ser reiniciados quando o app é redeployado.
- Para dados persistentes em produção, considere usar um banco de dados ou um serviço externo.

## Dependências

- Python 3.12+
- streamlit
- pandas
