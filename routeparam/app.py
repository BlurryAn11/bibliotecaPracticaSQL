from flask import Flask
app = Flask(__name__)   

@app.route('/usuario/<nombre>')
def perfil_uduario(nombre):
    return f'Perfil de: <strong>{nombre}</strong>'

@app.route('/post/<id>')
def ver_post(id):
    return f'Mostrando el Post: <strong>{id}</strong>'

@app.route('/categoria/<categoria>/<producto>')
def productos(categoria, producto):
    return f'Categoria: <strong>{categoria}</strong>, Producto: <strong>{producto}</strong>'   

if __name__ == '__main__':
    app.run(debug=True)