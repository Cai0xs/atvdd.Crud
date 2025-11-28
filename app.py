from flask import Flask, jsonify, request

app = Flask(__name__)

produtos = [
    {
        'id': 1,
        'nome': 'Celular',
        'Preco': 1500
    },
    {
        'id': 2,
        'nome': 'Pc Gamer',
        'preco': 5000
    },
    {
        'id': 3,
        'nome': 'Placa de video',
        'preco': 2500
    },
    {
        
    'id': 4,
    'nome': 'Gabinete',
    'preco': 500
    }
]

@app.route('/produtos', methods= ['GET'])
def consultar_produtos():
    return jsonify(produtos)

app.route('/produtos/<int:id>', methods=['GET'])
def consultar_por_id(id):
    for produto in produto:
        if produto.get('id') == id:
            return jsonify(produto)
        
@app.route('/produtos', methods=['POST'])
def cadastrar_produto():
    novo_produto = request.get_json()
    produtos.append(novo_produto)
    return jsonify(produtos)

@app.route('//<int:id>', methods=['PUT'])
def atualizar_por_id(id):
    atualizar_produto = request.get_json()
    for indice,produto in enumerate(produtos):
        if produto.get('id') == id:
            produtos[indice].update(atualizar_produto)
    return jsonify(produtos[indice])

@app.route('/produtos/<int:id>', methods=['DELETE'])
def excluir_produto_por_id(id):
    for indice,produto in enumerate(produtos):
        if produto.get('id') == id:
            del produtos[indice]
    return jsonify(produtos)

app.run(port=8080, host='localhost', debug=True)
