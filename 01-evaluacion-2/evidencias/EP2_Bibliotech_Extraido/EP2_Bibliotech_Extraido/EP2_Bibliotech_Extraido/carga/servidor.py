"""Servidor HTTP multihilo optimizado para pruebas de carga de BiblioTech."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import urllib.parse

CATALOGO = [
    {"id": 1, "titulo": "La casa de los espiritus", "autor": "Isabel Allende"},
    {"id": 2, "titulo": "Cien anos de soledad", "autor": "Gabriel Garcia Marquez"},
    {"id": 3, "titulo": "El principito", "autor": "Antoine de Saint-Exupery"},
]


class ManejadorBiblioTech(BaseHTTPRequestHandler):
    """Procesa las peticiones HTTP de forma concurrente."""

    def do_GET(self):
        """Atiende las peticiones de busqueda sin bloqueos sincronos ni retardo."""
        parsed_path = urllib.parse.urlparse(self.path)

        if parsed_path.path == "/buscar":
            params = urllib.parse.parse_qs(parsed_path.query)
            query = params.get("titulo", [""])[0].lower()

            resultados = [
                libro for libro in CATALOGO
                if query in libro["titulo"].lower()
            ]

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(resultados).encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        """Omite los logs por cada peticion para no ralentizar la consola."""
        pass


def ejecutar_servidor(puerto=8081):
    """Instancia y levanta el servidor HTTP con soporte multihilo."""
    servidor = ThreadingHTTPServer(("localhost", puerto), ManejadorBiblioTech)
    print(f"Servidor BiblioTech corriendo en http://localhost:{puerto}")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        servidor.server_close()


if __name__ == "__main__":
    ejecutar_servidor()
