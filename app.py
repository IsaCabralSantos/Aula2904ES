from controller.usuario_controller import UsuarioController
from view.usuario_view_web import UsuarioViewWeb

def create_app():
    controller = UsuarioController(None)
    view = UsuarioViewWeb(controller)
    return view.app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)