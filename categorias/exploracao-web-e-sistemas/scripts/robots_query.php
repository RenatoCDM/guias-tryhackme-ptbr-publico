<?php
$pdo = new PDO("mysql:host=$servername;dbname=$dbname;charset=utf8mb4", $username, $password);
echo "ROBOT_BEGIN\n";
foreach ($pdo->query('SELECT id, username, password, `group` FROM users') as $row) {
    echo $row['id'] . '|' . $row['username'] . '|' . $row['password'] . '|' . $row['group'] . "\n";
}
echo "ROBOT_END\n";
?>
