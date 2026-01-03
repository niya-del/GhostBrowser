#!/bin/bash
echo "Démarrage du projet Ghost in the Browser..."

# Installer les dépendances
echo "Installation des dépendances..."
pip install -r requirements.txt

# Démarrer le serveur dans un thread séparé
echo "Démarrage du serveur local..."
cd mini-website && python -m http.server 8000 &
SERVER_PID=$!
cd ..

# Attendre un peu pour que le serveur démarre
sleep 3

# Exécuter l'automatisation
echo "Exécution de l'automatisation..."
python automatisation/auto.py

# Arrêter le serveur
kill $SERVER_PID

echo "Projet terminé."