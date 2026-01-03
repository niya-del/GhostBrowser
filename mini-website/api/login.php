<?php
session_start();

$users = [
    'admin' => 'admin123',
    'user1' => 'password1',
    'user2' => 'password2'
];

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $username = $_POST['username'] ?? '';
    $password = $_POST['password'] ?? '';
    
    if (isset($users[$username]) && $users[$username] === $password) {
        $_SESSION['username'] = $username;
        $_SESSION['logged_in'] = true;
        header('Location: ../dashboard.html');
        exit();
    } else {
        header('Location: ../login.html?error=1');
        exit();
    }
} else {
    header('Location: ../login.html');
    exit();
}
?>