import subprocess
import sys
import os
import threading
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import json

def start_local_server():
    """Démarre le serveur local dans un thread séparé"""
    import http.server
    import socketserver
    
    port = 8000
    directory = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "mini-website")
    
    os.chdir(directory)
    
    handler = http.server.SimpleHTTPRequestHandler
    httpd = socketserver.TCPServer(("", port), handler)
    
    print(f"Serveur démarré sur le port {port}")
    print(f"Site accessible à l'adresse: http://localhost:{port}")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nArrêt du serveur...")
        httpd.shutdown()

def run_automation():
    """Exécute le script d'automatisation"""
    # Configuration
    config = {
        "website_url": "http://localhost:8000/login.html",
        "username": "admin",
        "password": "admin123",
        "recipient": "testuser@example.com",
        "message": "Ce message a été envoyé automatiquement par un bot Ghost in the Browser.",
        "post_title": "Publication automatique",
        "post_content": "Ce contenu a été publié automatiquement par un script d'automatisation."
    }
    
    print("""
    ====================================
    GHOST IN THE BROWSER - P4-C1
    Automatisation après authentification
    ====================================
    """)
    
    # Initialiser le bot
    options = webdriver.ChromeOptions()
    options.add_argument('--disable-notifications')
    # Décommentez la ligne suivante pour exécuter en mode headless
    # options.add_argument('--headless')
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    wait = WebDriverWait(driver, 10)
    
    try:
        # Étape 1: Connexion
        print(f"Connexion à {config['website_url']}")
        driver.get(config["website_url"])
        
        # Remplir le formulaire
        username_field = wait.until(
            EC.presence_of_element_located((By.NAME, "username"))
        )
        username_field.send_keys(config["username"])
        
        password_field = driver.find_element(By.NAME, "password")
        password_field.send_keys(config["password"])
        
        # Soumettre
        password_field.send_keys(Keys.RETURN)
        time.sleep(2)
        
        # Vérifier la connexion
        try:
            wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
            page_source = driver.page_source
            if "Bienvenue" in page_source or "dashboard" in driver.current_url or "admin" in page_source.lower():
                print("✅ Connexion réussie!")
                
                # Prendre une capture d'écran
                driver.save_screenshot("1_login_success.png")
                print("📸 Capture d'écran: 1_login_success.png")
            else:
                print("❌ Échec de connexion - pas d'indicateur de succès")
                return False
        except Exception as e:
            print(f"❌ Échec de connexion: {e}")
            return False
        
        # Étape 2: Envoyer un message
        print(f"Envoi d'un message à {config['recipient']}")
        
        # Aller à la page de messagerie
        message_link = wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Envoyer un message"))
        )
        message_link.click()
        
        # Remplir le formulaire
        recipient_field = wait.until(
            EC.presence_of_element_located((By.NAME, "recipient"))
        )
        recipient_field.send_keys(config["recipient"])
        
        message_field = driver.find_element(By.NAME, "message")
        message_field.send_keys(config["message"])
        
        # Envoyer
        submit_button = driver.find_element(By.XPATH, "//button[@type='submit']")
        submit_button.click()
        
        # Vérifier l'envoi
        time.sleep(2)
        try:
            wait.until(EC.url_contains("dashboard.html"))
            print("✅ Message envoyé avec succès!")
        except:
            page_source = driver.page_source
            if "Message envoyé" in page_source or "success" in page_source or "envoyé" in page_source:
                print("✅ Message envoyé avec succès!")
            else:
                print("⚠️ Message peut-être envoyé, mais pas de confirmation claire")
        
        # Prendre une capture d'écran
        driver.save_screenshot("2_message_sent.png")
        print("📸 Capture d'écran: 2_message_sent.png")
        
        # Étape 3: Créer une publication
        print(f"Création d'une publication: {config['post_title']}")
        
        # Aller à la page de publication
        post_link = wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Créer une publication"))
        )
        post_link.click()
        
        # Remplir le formulaire
        title_field = wait.until(
            EC.presence_of_element_located((By.NAME, "title"))
        )
        title_field.send_keys(config["post_title"])
        
        content_field = driver.find_element(By.NAME, "content")
        content_field.send_keys(config["post_content"])
        
        # Publier
        publish_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Publier')]")
        publish_button.click()
        
        # Attendre la redirection vers le tableau de bord
        time.sleep(2)
        try:
            wait.until(EC.url_contains("dashboard.html"))
            print("✅ Publication créée!")
        except:
            print("✅ Publication peut-être créée!")
        
        # Prendre une capture d'écran
        driver.save_screenshot("3_post_created.png")
        print("📸 Capture d'écran: 3_post_created.png")
        
        print("\n" + "="*50)
        print("✅ AUTOMATISATION TERMINÉE AVEC SUCCÈS!")
        print("="*50)
        print("\nActions réalisées:")
        print("1. Connexion au site web")
        print("2. Envoi d'un message")
        print("3. Publication d'un contenu")
        print("\nLe 'Ghost in the Browser' a agi à la place de l'utilisateur!")
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur: {e}")
        driver.save_screenshot("error.png")
        print("📸 Capture d'erreur: error.png")
        return False
    
    finally:
        # Attendre un peu avant de fermer pour voir le résultat
        time.sleep(3)
        driver.quit()
        print("👋 Navigateur fermé")

def main():
    """Fonction principale pour exécuter le projet complet"""
    print("Démarrage du projet Ghost in the Browser...")
    print("1. Démarrage du serveur local...")
    print("2. Exécution de l'automatisation...")
    
    # Démarrer le serveur dans un thread séparé
    server_thread = threading.Thread(target=start_local_server)
    server_thread.daemon = True
    server_thread.start()
    
    # Attendre un peu pour que le serveur démarre
    time.sleep(2)
    
    # Exécuter l'automatisation
    success = run_automation()
    
    if success:
        print("\n🎉 Le projet Ghost in the Browser s'est exécuté avec succès!")
        print("Le bot a démontré comment un script peut agir au nom d'un utilisateur après authentification.")
    else:
        print("\n💥 Une erreur s'est produite lors de l'exécution du projet.")

if __name__ == "__main__":
    main()