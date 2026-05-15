from flask import Flask, request, render_template, redirect, url_for
import os
from dotenv import load_dotenv
import google.generativeai as genai
import tempfile

# Carregar variáveis de ambiente
load_dotenv()

# Configurar a API do Gemini
API_KEY = os.getenv('GEMINI_API_KEY')
if not API_KEY:
    raise ValueError("GEMINI_API_KEY não encontrada. Configure no arquivo .env")

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-2.0-flash')

app = Flask(__name__)

# Configurações de upload
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'py', 'js', 'java', 'cpp', 'c', 'html', 'css', 'php', 'rb', 'go', 'rs', 'ts'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def analyze_code_with_ai(code_content, language):
    prompt = f"""
Analise o seguinte código em {language} passo a passo usando Chain-of-Thought:

1. Identifique a linguagem de programação e o propósito geral do código.
2. Explique o objetivo principal do código.
3. Documente cada função ou método presente:
   - Nome da função
   - Parâmetros e seus tipos
   - Retorno e tipo
   - Descrição do que faz
4. Descreva as variáveis principais e suas finalidades.
5. Identifique estruturas de dados utilizadas.
6. Sugira melhorias seguindo boas práticas de Clean Code:
   - Legibilidade
   - Manutenibilidade
   - Eficiência
   - Segurança
7. Gere uma documentação técnica organizada em formato Markdown.

Código a analisar:
{code_content}

Responda em português brasileiro de forma clara e didática.
"""
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Erro ao analisar o código: {str(e)}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return render_template('index.html', error='Nenhum arquivo selecionado')
    
    file = request.files['file']
    if file.filename == '':
        return render_template('index.html', error='Nenhum arquivo selecionado')
    
    if file and allowed_file(file.filename):
        # Salvar arquivo temporariamente
        filename = file.filename
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Ler conteúdo
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                code_content = f.read()
        except UnicodeDecodeError:
            return render_template('index.html', error='Arquivo não pôde ser lido. Verifique se é um arquivo de texto.')
        
        # Identificar linguagem pela extensão
        ext = filename.rsplit('.', 1)[1].lower()
        language_map = {
            'py': 'Python',
            'js': 'JavaScript',
            'java': 'Java',
            'cpp': 'C++',
            'c': 'C',
            'html': 'HTML',
            'css': 'CSS',
            'php': 'PHP',
            'rb': 'Ruby',
            'go': 'Go',
            'rs': 'Rust',
            'ts': 'TypeScript'
        }
        language = language_map.get(ext, 'Desconhecida')
        
        # Analisar com IA
        analysis = analyze_code_with_ai(code_content, language)
        
        # Limpar arquivo
        os.remove(filepath)
        
        return render_template('index.html', analysis=analysis, filename=filename)
    else:
        return render_template('index.html', error='Tipo de arquivo não permitido. Use extensões: ' + ', '.join(ALLOWED_EXTENSIONS))

if __name__ == '__main__':
    app.run(debug=True)