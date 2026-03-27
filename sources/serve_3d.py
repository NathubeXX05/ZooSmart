# serveur local pour la vue 3D
# ca va remplacer ursina qui bug sur certaines machines

import http.server
import socketserver
import json
import webbrowser
import os
import sys

# Ajouter le root au path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from db.db import ZooSmartDB

PORT = 8000

class ZooRequestHandler(http.server.SimpleHTTPRequestHandler):
    # serveur et requetes API au meme endroit

    
    def do_GET(self):
        if self.path == '/api/animals':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            db = ZooSmartDB()
            animals = db.get_animals()
            # ajout des donnees pour la db

            try:
                conn = db._get_connection()
                rows = conn.execute("SELECT * FROM Animaux").fetchall()
                full_data = [dict(r) for r in rows]
                # Mapping noms de colonnes SQL pour le frontend JS
                for d in full_data:
                    d['name'] = d['nom']
                    d['species'] = d['espece']
                    d['status'] = d['statut_sante']
                self.wfile.write(json.dumps(full_data).encode())
            except Exception as e:
                print(f"erreur sur l'API: {e}")

                self.wfile.write(b'[]')
        else:
            return super().do_GET()

def start_server():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # On autorise le réemploi du port
    socketserver.TCPServer.allow_reuse_address = True
    
    with socketserver.TCPServer(("", PORT), ZooRequestHandler) as httpd:
        print(f"serveur pret au port {PORT}")

        webbrowser.open(f"http://localhost:{PORT}/world_3d.html")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("fermeture du serveur")

            httpd.server_close()

if __name__ == "__main__":
    start_server()
