from flask import Flask, jsonify

class UsuarioViewWeb:
    def __init__(self, controller):
        self.app = Flask(__name__)
        self.controller = controller
        self._configurar_rotas()

    def _configurar_rotas(self):

        @self.app.route("/usuarios", methods=["GET"])
        def listar_usuarios():
            usuarios = self.controller.service.listar_usuarios()
            
            return jsonify([
                {
                    "id": u.id,
                    "nome": u.nome,
                    "email": u.email
                }
                for u in usuarios
            ])

    def run(self):
        self.app.run(debug=True)