# Prova individual online (Streamlit + Google Sheets)

Janela flexível: cada aluno começa quando quiser (entre `abertura` e `fecho`) e tem `duracao_min` minutos.
Cada aluno vê uma versão própria da prova (parâmetros gerados a partir do email + `sal` secreto).

## 1. Google Cloud (uma vez)
1. console.cloud.google.com → novo projeto.
2. APIs e serviços → ativar **Google Sheets API**.
3. Credenciais → **Conta de serviço** → criar → separador *Chaves* → *Adicionar chave (JSON)*. Guarda o ficheiro.
4. Credenciais → **ID de cliente OAuth** (tipo *Aplicação Web*). Em *URIs de redirecionamento autorizados* põe:
   `http://localhost:8501/oauth2callback` e, depois do deploy, `https://O-TEU-APP.streamlit.app/oauth2callback`.
   Copia `client_id` e `client_secret`. (Ecrã de consentimento: tipo *Externo*; se estiver em "Teste", adiciona os emails dos alunos como utilizadores de teste ou publica a app.)

## 2. Google Sheet (no teu Drive)
1. Cria uma folha nova. O ID está no URL, entre `/d/` e `/edit`.
2. Aba `alunos`: A1 = `email`, A2 em diante = um email por linha (os emails que os alunos usam no Google).
3. **Partilha a folha** (Editor) com o `client_email` da conta de serviço.
4. As abas `log` e `notas` são criadas pela app.

## 3. Correr localmente
```
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
mkdir .streamlit && cp secrets.toml.example .streamlit/secrets.toml   # e preenche
streamlit run app.py
```

## 4. GitHub + Streamlit Community Cloud
1. Repositório **privado** com estes ficheiros (o `.gitignore` já exclui os segredos).
2. share.streamlit.io → *New app* → escolhe o repo, branch e `app.py`.
3. *Advanced settings → Secrets*: cola o conteúdo do `secrets.toml` (com `redirect_uri` do URL final).
4. Atualiza o URI de redirecionamento no Google Cloud com o URL final e partilha o link com os alunos.

## 5. Antes do dia
- Ensaio com 2–3 contas: fechar o separador a meio, cortar a internet, abrir em dois dispositivos.
- Teste com vários acessos em simultâneo.
- Abrir a app uns minutos antes (apps gratuitas adormecem).
- Plano B: tempo extra no painel do professor; versão em PDF para quem não conseguir entrar.

## Estrutura
- `app.py` interface (inclui, no painel do professor, o separador *Corrigir abertas*)
- `questoes.py` a prova (Aulas 1 a 5: 9 questões, 20 valores, versões individuais; cada questão tem o campo `aula`)
- `testar_prova.py` teste de robustez: `python testar_prova.py`
- `correcao.py` notas automáticas · `folha.py` Google Sheets · `estado.py` estado do aluno
