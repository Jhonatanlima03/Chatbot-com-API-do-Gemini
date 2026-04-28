# 🤖 Chatbot com API do Gemini

Este projeto é um chatbot simples desenvolvido em Python utilizando a API do Google Gemini. Ele permite que o usuário envie mensagens via terminal e receba respostas geradas por inteligência artificial em tempo real.

🚧 **Projeto em construção:** esta é uma versão inicial via terminal. Em breve, o projeto contará com uma interface gráfica (web), proporcionando uma experiência mais interativa e amigável ao usuário.

---

## 🚀 Tecnologias utilizadas

* Python
* Biblioteca `google-genai`
* `python-dotenv` para gerenciamento de variáveis de ambiente

---

## 📁 Estrutura do projeto

```
.
├── chatbot.py
├── .env.example
└── README.md
```

---

## ⚙️ Como executar o projeto

### 1. Clone o repositório

```
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

---

### 2. Instale as dependências

```
pip install google-genai python-dotenv
```

---

### 3. Configure sua chave da API

Crie um arquivo chamado `.env` na raiz do projeto e adicione:

```
GEMINI_API_KEY=sua_chave_aqui
```

Você pode usar o arquivo `.env.example` como base.

---

### 4. Execute o projeto

```
python chatbot.py
```

---

## 💬 Como usar

* Digite qualquer pergunta no terminal
* O chatbot responderá utilizando a API do Gemini
* Para encerrar, digite:

```
sair
```

---

## 🔐 Segurança

* A chave da API NÃO está incluída no projeto
* O arquivo `.env` está no `.gitignore`
* Nunca compartilhe sua chave publicamente

---

## 📌 Observações

Este projeto tem fins educacionais e faz parte do meu aprendizado em:

* Inteligência Artificial
* Integração com APIs
* Boas práticas de desenvolvimento

---

## 👨‍💻 Autor

Desenvolvido por Jhonatan Fagundes Pires de Lima

---
