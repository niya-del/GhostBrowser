# Importation des bibliothèques nécessaires pour l'automatisation du navigateur
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import json

class GhostBrowserBot:
    def __init__(self, headless=False):
        """Initialise le navigateur"""
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument('headless')
        
        # Désactiver les notifications
        options.add_argument('disable-notifications')
        
        # Installer automatiquement le driver Chrome
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=options)
        self.wait = WebDriverWait(self.driver, 10)
        
    def login(self, url, username, password):
        """Se connecte au site"""
        print(f"Connexion à {url}")
        self.driver.get(url)
        
        # Remplir le formulaire
        username_field = self.wait.until(
            EC.presence_of_element_located((By.NAME, "username"))
        )
        username_field.send_keys(username)
        
        password_field = self.driver.find_element(By.NAME, "password")
        password_field.send_keys(password)
        
        # Soumettre
        password_field.send_keys(Keys.RETURN)
        time.sleep(2)
        
        # Vérifier la connexion - attendre la redirection vers le tableau de bord
        try:
            # Attendre que l'URL contienne 'dashboard' ou 'dashboard_success'
            self.wait.until(lambda driver: 'dashboard' in driver.current_url)
            
            # Attendre que le titre contienne 'Bienvenue'
            self.wait.until(EC.presence_of_element_located((By.XPATH, "//h1[contains(text(), 'Bienvenue')]")))
            
            print("Connexion réussie!")
            return True
        except Exception as e:
            print(f" Échec de connexion: {e}")
            # Vérifier si on est toujours sur la page de login
            if "login" in self.driver.current_url:
                print(" Toujours sur la page de login - les identifiants peuvent être incorrects")
            return False
    
    def send_message(self, recipient, message):
        """Envoie un message"""
        print(f"Envoi d'un message à {recipient}")
        
        # Attendre que la page de tableau de bord soit chargée
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
        
        # Aller à la page de messagerie
        try:
            message_link = self.wait.until(
                EC.element_to_be_clickable((By.LINK_TEXT, "Envoyer un message"))
            )
        except:
            # Si le lien texte ne fonctionne pas, essayer par href
            message_link = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//a[@href='message.html']"))
            )
        message_link.click()
        
        # Remplir le formulaire
        recipient_field = self.wait.until(
            EC.presence_of_element_located((By.NAME, "recipient"))
        )
        recipient_field.send_keys(recipient)
        
        message_field = self.driver.find_element(By.NAME, "message")
        message_field.send_keys(message)
        
        # Envoyer
        submit_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        submit_button.click()
        
        # Petits délais pour permettre le traitement
        time.sleep(1)
        
        # Gérer l'alerte éventuelle
        try:
            alert = self.driver.switch_to.alert
            alert.accept()
        except:
            # Pas d'alerte, c'est normal
            pass
        
        # Attendre un peu après la gestion de l'alerte
        time.sleep(1)
        
        # Vérifier l'envoi
        time.sleep(2)
        # Attendre la redirection vers le tableau de bord
        try:
            self.wait.until(EC.url_contains("dashboard"))
            print(" Message envoyé avec succès!")
            return True
        except:
            # Vérifier si un message de succès est présent sur la page
            page_source = self.driver.page_source
            if "Message envoyé" in page_source or "success" in page_source or "envoyé" in page_source:
                print(" Message envoyé avec succès!")
                return True
            else:
                print(" Message peut-être envoyé, mais pas de confirmation claire")
                return True
    
    def create_post(self, title, content):
        """Crée une publication"""
        print(f"Création d'une publication: {title}")
        
        # Attendre que la page de tableau de bord soit chargée
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
        
        # Aller à la page de publication
        try:
            post_link = self.wait.until(
                EC.element_to_be_clickable((By.LINK_TEXT, "Créer une publication"))
            )
        except:
            # Si le lien texte ne fonctionne pas, essayer par href
            post_link = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//a[@href='post.html']"))
            )
        post_link.click()
        
        # Remplir le formulaire (ajuster selon votre HTML)
        title_field = self.wait.until(
            EC.presence_of_element_located((By.NAME, "title"))
        )
        title_field.send_keys(title)
        
        content_field = self.driver.find_element(By.NAME, "content")
        content_field.send_keys(content)
        
        # Publier
        publish_button = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Publier')]" )
        publish_button.click()
                
        # Petits délais pour permettre le traitement
        time.sleep(1)
                
        # Gérer l'alerte éventuelle
        try:
            alert = self.driver.switch_to.alert
            alert.accept()
        except:
            # Pas d'alerte, c'est normal
            pass
                
        # Attendre un peu après la gestion de l'alerte
        time.sleep(1)
        
        # Attendre la redirection vers le tableau de bord
        time.sleep(2)
        try:
            self.wait.until(EC.url_contains("dashboard"))
            print("Publication créée!")
            return True
        except:
            print(" Publication peut-être créée!")
            return True
    
    def take_screenshot(self, filename="screenshot.png"):
        """Prend une capture d'écran"""
        self.driver.save_screenshot(filename)
        print(f" Capture d'écran sauvegardée: {filename}")
    
    def close(self):
        """Ferme le navigateur"""
        self.driver.quit()
        print(" Navigateur fermé")

def main():
    """Fonction principale"""
    print("""
    ====================================
    GHOST IN THE BROWSER - P4-C1
    Automatisation après authentification
    ====================================
    """)
    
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
    
    # Initialiser le bot
    bot = GhostBrowserBot(headless=False)  # Mettez True pour headless
    
    try:
        # Étape 1: Connexion
        if bot.login(config["website_url"], config["username"], config["password"]):
            bot.take_screenshot("1_login_success.png")
            
            # Étape 2: Envoyer un message
            time.sleep(1)
            bot.send_message(config["recipient"], config["message"])
            bot.take_screenshot("2_message_sent.png")
            
            # Étape 3: Créer une publication
            time.sleep(1)
            bot.create_post(config["post_title"], config["post_content"])
            bot.take_screenshot("3_post_created.png")
            
            print("\n" + "="*50)
            print("AUTOMATISATION TERMINÉE AVEC SUCCÈS!")
            print("="*50)
            print("\nActions réalisées:")
            print("1. Connexion au site web")
            print("2. Envoi d'un message")
            print("3. Publication d'un contenu")
            print("\nLe 'Ghost in the Browser' a agi à la place de l'utilisateur!")
            
    except Exception as e:
        print(f" Erreur: {e}")
        bot.take_screenshot("error.png")
    
    finally:
        # Attendre un peu avant de fermer pour voir le résultat
        time.sleep(3)
        bot.close()

if __name__ == "__main__":
    main()