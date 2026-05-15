# Assistente Programador

Uma aplicação web que utiliza IA generativa para analisar arquivos de código enviados pelo usuário e gerar automaticamente uma documentação técnica detalhada.

## 🚀 Funcionalidades

- Upload de arquivos de código (Python, JavaScript, Java, C++, etc.)
- Análise automática com IA usando Google Gemini
- Geração de documentação técnica organizada
- Interface web moderna e responsiva
- Suporte a múltiplas linguagens de programação

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python com Flask
- **Frontend**: HTML5 e CSS3 puro
- **IA**: Google Gemini API
- **Outros**: python-dotenv para variáveis de ambiente

## 📋 Pré-requisitos

- Python 3.8 ou superior
- Conta Google AI Studio (para obter API key)
- VS Code (recomendado)

## 🔧 Instalação e Configuração

### 1. Clone ou baixe o projeto

```bash
# Navegue até o diretório do projeto
cd assistente-programador
```

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

### 3. Configure a API Key do Gemini

1. Acesse [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Crie uma nova API key
3. Copie o arquivo `.env.example` para `.env`
4. Cole sua API key no arquivo `.env`:

```
GEMINI_API_KEY=sua_api_key_aqui
```

## ▶️ Como Executar

### No VS Code:

1. Abra o projeto no VS Code
2. Abra o terminal integrado (Ctrl + `)
3. Execute o comando:

```bash
python app.py
```

4. Abra o navegador e acesse: `http://127.0.0.1:5000`

### Alternativamente no terminal:

```bash
python app.py
```

## 📁 Estrutura do Projeto

```
assistente-programador/
├── app.py                 # Arquivo principal do Flask
├── requirements.txt       # Dependências Python
├── .env.example          # Exemplo de configuração de ambiente
├── README.md             # Este arquivo
├── templates/
│   └── index.html        # Template da página principal
├── static/
│   └── styles.css        # Estilos CSS
└── uploads/              # Pasta para arquivos temporários (criada automaticamente)
```

## 🔍 Como Usar

1. Na página inicial, clique em "Escolher arquivo"
2. Selecione um arquivo de código fonte
3. Clique em "Analisar Código"
4. Aguarde a análise da IA
5. Visualize a documentação gerada

## 🛡️ Segurança

- Validação de tipos de arquivo permitidos
- Limitação de tamanho de arquivo (16MB)
- Arquivos temporários são removidos após processamento
- Uso de variáveis de ambiente para chaves sensíveis

## 🤖 Engenharia de Prompt

O sistema utiliza a técnica Chain-of-Thought para gerar prompts detalhados:

1. Identificação da linguagem
2. Análise do propósito do código
3. Documentação de funções e variáveis
4. Sugestões de melhorias seguindo Clean Code
5. Geração de documentação técnica em Markdown

## 📝 Suporte a Linguagens

- Python (.py)
- JavaScript (.js)
- Java (.java)
- C++ (.cpp)
- C (.c)
- HTML (.html)
- CSS (.css)
- PHP (.php)
- Ruby (.rb)
- Go (.go)
- Rust (.rs)
- TypeScript (.ts)

## 🐛 Tratamento de Erros

- Arquivos não suportados
- Problemas de leitura de arquivo
- Erros na API do Gemini
- Arquivos muito grandes

## 📄 Licença

Este projeto é para fins educacionais.

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues e pull requests.