<?php
session_start();

// Vérifier si l'utilisateur est connecté
if (!isset($_SESSION['logged_in']) || !$_SESSION['logged_in']) {
    header('Location: ../login.html');
    exit();
}

// Récupérer les données du formulaire
$recipient = $_POST['recipient'] ?? '';
$message = $_POST['message'] ?? '';

if ($recipient && $message) {
    // Ici vous pouvez ajouter le code pour enregistrer le message dans une base de données
    // Pour l'exemple, on enregistre dans un fichier
    $log_data = [
        'recipient' => $recipient,
        'message' => $message,
        'sender' => $_SESSION['username'],
        'timestamp' => date('Y-m-d H:i:s')
    ];
    
    // Sauvegarder dans un fichier (pour démonstration)
    file_put_contents('messages.log', json_encode($log_data) . "\n", FILE_APPEND | LOCK_EX);
    
    // Rediriger avec succès
    header('Location: ../dashboard.html');
    exit();
} else {
    echo 'Erreur: Données manquantes';
}
?>