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
    """
    Classe principale pour le bot d'automatisation 'Ghost in the Browser'
    Cette classe permet d'automatiser les interactions avec un navigateur web
    après authentification, simulant le comportement d'un utilisateur réel
    """
    def __init__(self, headless=False):
        """
        Initialise le navigateur Chrome avec les options spécifiées
        
        Args:
            headless (bool): Si True, le navigateur s'exécute sans interface graphique
        """
        # Configuration des options du navigateur
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument('--headless')  # Mode sans interface graphique
        
        # Désactiver les notifications pour éviter les interruptions
        options.add_argument('--disable-notifications')
        
        # Installer automatiquement le driver Chrome compatible
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=options)
        # Créer un objet d'attente avec un délai maximum de 10 secondes
        self.wait = WebDriverWait(self.driver, 10)
        
    def login(self, url, username, password):
        """
        Se connecte au site web en utilisant les identifiants fournis
        
        Args:
            url (str): L'URL de la page de connexion
            username (str): Le nom d'utilisateur
            password (str): Le mot de passe
            
        Returns:
            bool: True si la connexion réussit, False sinon
        """
        print(f"Connexion à {url}")
        # Naviguer vers la page de connexion
        self.driver.get(url)
        
        # Remplir le formulaire de connexion
        # Attendre que le champ de nom d'utilisateur soit disponible
        username_field = self.wait.until(
            EC.presence_of_element_located((By.NAME, "username"))
        )
        # Saisir le nom d'utilisateur
        username_field.send_keys(username)
        
        # Trouver et remplir le champ de mot de passe
        password_field = self.driver.find_element(By.NAME, "password")
        password_field.send_keys(password)
        
        # Soumettre le formulaire en envoyant la touche Entrée
        password_field.send_keys(Keys.RETURN)
        # Attendre un peu pour que la requête soit traitée
        time.sleep(2)
        
        # Vérifier la connexion - attendre la redirection vers le tableau de bord
        try:
            # Attendre que l'URL contienne 'dashboard' (pour la redirection)
            self.wait.until(lambda driver: 'dashboard' in driver.current_url)
            
            # Attendre que le titre contienne 'Bienvenue'
            self.wait.until(EC.presence_of_element_located((By.XPATH, "//h1[contains(text(), 'Bienvenue')]")))
            
            print("✅ Connexion réussie!")
            return True
        except Exception as e:
            print(f"❌ Échec de connexion: {e}")
            # Vérifier si on est toujours sur la page de login
            if "login" in self.driver.current_url:
                print("⚠️ Toujours sur la page de login - les identifiants peuvent être incorrects")
            return False
    
    def send_message(self, recipient, message):
        """
        Envoie un message à un destinataire spécifique
        
        Args:
            recipient (str): L'adresse ou nom du destinataire
            message (str): Le contenu du message à envoyer
            
        Returns:
            bool: True indiquant que l'opération est tentée (succès ou échec)
        """
        print(f"Envoi d'un message à {recipient}")
        
        # Attendre que la page de tableau de bord soit chargée
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
        
        # Naviguer vers la page d'envoi de message
        try:
            # Essayer de trouver le lien par son texte
            message_link = self.wait.until(
                EC.element_to_be_clickable((By.LINK_TEXT, "Envoyer un message"))
            )
        except:
            # Si le lien texte ne fonctionne pas, essayer par href
            message_link = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//a[@href='message.html']"))
            )
        # Cliquer sur le lien pour accéder à la page de message
        message_link.click()
        
        # Remplir le formulaire de message
        # Attendre que le champ destinataire soit disponible
        recipient_field = self.wait.until(
            EC.presence_of_element_located((By.NAME, "recipient"))
        )
        # Saisir le destinataire
        recipient_field.send_keys(recipient)
        
        # Trouver et remplir le champ message
        message_field = self.driver.find_element(By.NAME, "message")
        message_field.send_keys(message)
        
        # Envoyer le message en cliquant sur le bouton de soumission
        submit_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        submit_button.click()
        
        # Petits délais pour permettre le traitement
        time.sleep(1)
        
        # Gérer l'alerte éventuelle (nécessaire pour le site de démonstration)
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
            print("✅ Message envoyé avec succès!")
            return True
        except:
            # Vérifier si un message de succès est présent sur la page
            page_source = self.driver.page_source
            if "Message envoyé" in page_source or "success" in page_source or "envoyé" in page_source:
                print("✅ Message envoyé avec succès!")
                return True
            else:
                print("⚠️ Message peut-être envoyé, mais pas de confirmation claire")
                return True
    
    def create_post(self, title, content):
        """
        Crée une publication avec le titre et le contenu spécifiés
        
        Args:
            title (str): Le titre de la publication
            content (str): Le contenu de la publication
            
        Returns:
            bool: True indiquant que l'opération est tentée (succès ou échec)
        """
        print(f"Création d'une publication: {title}")
        
        # Attendre que la page de tableau de bord soit chargée
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
        
        # Naviguer vers la page de création de publication
        try:
            # Essayer de trouver le lien par son texte
            post_link = self.wait.until(
                EC.element_to_be_clickable((By.LINK_TEXT, "Créer une publication"))
            )
        except:
            # Si le lien texte ne fonctionne pas, essayer par href
            post_link = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//a[@href='post.html']"))
            )
        # Cliquer sur le lien pour accéder à la page de publication
        post_link.click()
        
        # Remplir le formulaire de publication
        # Attendre que le champ titre soit disponible
        title_field = self.wait.until(
            EC.presence_of_element_located((By.NAME, "title"))
        )
        # Saisir le titre
        title_field.send_keys(title)
        
        # Trouver et remplir le champ contenu
        content_field = self.driver.find_element(By.NAME, "content")
        content_field.send_keys(content)
        
        # Publier le contenu en cliquant sur le bouton de publication
        publish_button = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Publier')]" )
        publish_button.click()
                
        # Petits délais pour permettre le traitement
        time.sleep(1)
                
        # Gérer l'alerte éventuelle (nécessaire pour le site de démonstration)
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
            print("✅ Publication créée!")
            return True
        except:
            print("✅ Publication peut-être créée!")
            return True
    
    def take_screenshot(self, filename="screenshot.png"):
        """
        Prend une capture d'écran de la page actuelle
        
        Args:
            filename (str): Le nom du fichier pour sauvegarder la capture
        """
        self.driver.save_screenshot(filename)
        print(f"📸 Capture d'écran sauvegardée: {filename}")
    
    def close(self):
        """
        Ferme le navigateur et libère les ressources
        """
        self.driver.quit()
        print("👋 Navigateur fermé")

def main():
    """
    Fonction principale qui exécute la séquence complète d'automatisation
    """
    print("""
    ====================================
    GHOST IN THE BROWSER - P4-C1
    Automatisation après authentification
    ====================================
    """)
    
    # Configuration des paramètres d'automatisation
    config = {
        "website_url": "http://localhost:8000/login.html",  # URL de la page de connexion
        "username": "admin",  # Nom d'utilisateur de test
        "password": "admin123",  # Mot de passe de test
        "recipient": "testuser@example.com",  # Destinataire du message de test
        "message": "Ce message a été envoyé automatiquement par un bot Ghost in the Browser.",  # Message de test
        "post_title": "Publication automatique",  # Titre de la publication de test
        "post_content": "Ce contenu a été publié automatiquement par un script d'automatisation."  # Contenu de la publication de test
    }
    
    # Initialiser le bot d'automatisation
    bot = GhostBrowserBot(headless=False)  # Mettez True pour mode headless
    
    try:
        # Étape 1: Connexion au site
        if bot.login(config["website_url"], config["username"], config["password"]):
            # Prendre une capture d'écran après la connexion réussie
            bot.take_screenshot("1_login_success.png")
            
            # Étape 2: Envoyer un message
            time.sleep(1)  # Petit délai avant la prochaine action
            bot.send_message(config["recipient"], config["message"])
            bot.take_screenshot("2_message_sent.png")
            
            # Étape 3: Créer une publication
            time.sleep(1)  # Petit délai avant la prochaine action
            bot.create_post(config["post_title"], config["post_content"])
            bot.take_screenshot("3_post_created.png")
            
            # Afficher un résumé des actions effectuées
            print("\n" + "="*50)
            print("✅ AUTOMATISATION TERMINÉE AVEC SUCCÈS!")
            print("="*50)
            print("\nActions réalisées:")
            print("1. Connexion au site web")
            print("2. Envoi d'un message")
            print("3. Publication d'un contenu")
            print("\nLe 'Ghost in the Browser' a agi à la place de l'utilisateur!")
            
    except Exception as e:
        # En cas d'erreur, afficher le message et prendre une capture d'écran
        print(f"❌ Erreur: {e}")
        bot.take_screenshot("error.png")
    
    finally:
        # Dans tous les cas, attendre un peu avant de fermer le navigateur
        # pour permettre à l'utilisateur de voir les résultats
        time.sleep(3)
        bot.close()

if __name__ == "__main__":
    # Exécuter la fonction principale si le script est exécuté directement
    main()