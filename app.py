from flask import Flask, render_template

app = Flask(__name__)

# Dados de exemplo para os produtos
produtos = [
    {"id": 1, "nome": "Vestido azul claro", "preco": 49.90, "imagem": "vestidoazulclaro.jpg"},
    {"id": 2, "nome": "Vestido preto", "preco": 129.90, "imagem": "vestidopreto.jpg"},
    {"id": 3, "nome": "Vestido vermelho", "preco": 150.90, "imagem": "vestidovermelho.jpg"},
    {"id": 4, "nome": "Vestido amarelo", "preco": 99.90, "imagem": "vestidoamarelo.jpg"},
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/produtos')
def mostrar_produtos():
    return render_template('produtos.html', produtos=produtos)

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

@app.route('/contato')
def contato():
    return render_template('contato.html')

if __name__ == '__main__':
    app.run(debug=True)