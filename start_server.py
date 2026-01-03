import http.server
import socketserver
import os
import webbrowser
import threading
import time

def start_server():
    """Démarre un serveur HTTP local pour le site web de démonstration"""
    port = 8000
    directory = "mini-website"
    
    # Changer le répertoire de travail
    os.chdir(directory)
    
    handler = http.server.SimpleHTTPRequestHandler
    httpd = socketserver.TCPServer(("", port), handler)
    
    print(f"Serveur démarré sur le port {port}")
    print(f"Site accessible à l'adresse: http://localhost:{port}")
    print("Pour accéder à la page de connexion: http://localhost:8000/login.html")
    print("Appuyez sur Ctrl+C pour arrêter le serveur")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nArrêt du serveur...")
        httpd.shutdown()

if __name__ == "__main__":
    start_server()