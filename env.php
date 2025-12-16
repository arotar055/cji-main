<?php
// файл: env.php — если ваш сервер обрабатывает PHP в cgi-bin или как обычный PHP
header('Content-Type: text/html; charset=utf-8');
$env = $_SERVER; // в PHP окружение CGI доступно через $_SERVER
ksort($env, SORT_FLAG_CASE | SORT_NATURAL); // сортировка по имени
?>
<!doctype html>
<html lang="ru">
<head><meta charset="utf-8"><title>CGI: Environment Variables</title>
<style>table{border-collapse:collapse;width:100%}th,td{border:1px solid #ccc;padding:6px;text-align:left;font-family:monospace}th{background:#f0f0f0}</style>
</head>
<body>
<h2>Переменные окружения CGI</h2>
<table><thead><tr><th>Имя</th><th>Значение</th></tr></thead><tbody>
<?php foreach($env as $k=>$v): ?>
  <tr><td><?php echo htmlspecialchars($k) ?></td><td><?php echo nl2br(htmlspecialchars($v)) ?></td></tr>
<?php endforeach; ?>
</tbody></table>
</body></html>
