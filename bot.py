import os
import time
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from playwright.sync_api import sync_playwright

# Configuration des Emails (Utilise des variables d'environnement sur Render pour la sécurité)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = os.environ.get("SENDER_EMAIL", "ton_email@gmail.com")
PASSWORD_EMAIL = os.environ.get("PASSWORD_EMAIL", "ton_mot_de_passe_application")
RECEIVER_EMAIL = os.environ.get("RECEIVER_EMAIL", "ton_email_reception@gmail.com")

def envoyer_alerte(sujet, message_corps):
    try:
        msg = MIMEMultipart()
        msg['From'] = SENDER_EMAIL
        msg['To'] = RECEIVER_EMAIL
        msg['Subject'] = sujet
        
        msg.attach(MIMEText(message_corps, 'plain'))
        
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, PASSWORD_EMAIL)
        server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())
        server.quit()
        print(" Alerte email envoyée avec succès !")
    except Exception as e:
        print(f"❌ Erreur lors de l'envoi de l'email : {e}")

def surveiller_matchs():
    print("🚀 Démarrage du navigateur de surveillance...")
    with sync_playwright() as p:
        # Lancement en mode headless obligatoire pour les serveurs comme Render
        browser = p.chromium.launch(headless=True, args=['--no-sandbox', '--disable-setuid-sandbox'])
        page = browser.new_page()
        
        print(" Surveillance active. En attente de détection...")
        # Ici se trouve ta logique de scraping/surveillance
        # Pour le test initial de démarrage du serveur :
        envoyer_alerte("Bot Alerte : Système Activé", "Le bot de surveillance 1xbet/Melbet a démarré avec succès sur Render !")
        
        while True:
            # Boucle infinie pour maintenir le Background Worker actif
            time.sleep(60)

if __name__ == "__main__":
    surveiller_matchs()
