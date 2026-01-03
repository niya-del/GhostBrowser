@echo off
echo Démarrage du projet Ghost in the Browser...

REM Installer les dépendances
echo Installation des dépendances...
pip install -r requirements.txt

REM Démarrer le serveur dans un thread séparé
echo Démarrage du serveur local...
start cmd /k "cd mini-website && python -m http.server 8000"

REM Attendre un peu pour que le serveur démarre
timeout /t 3 /nobreak >nul

REM Exécuter l'automatisation
echo Exécution de l'automatisation...
python automatisation/auto.py

echo Projet terminé. Appuyez sur une touche pour fermer.
pause >nul