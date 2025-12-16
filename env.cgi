#!/usr/bin/env python3
# файл: env.cgi
import os
import html

print("Content-Type: text/html; charset=utf-8")
print()  # пустая строка после заголовков

print("<!doctype html>")
print("<html lang='ru'>")
print("<head>")
print("  <meta charset='utf-8'>")
print("  <title>CGI: Environment Variables</title>")
print("  <style>")
print("    table{border-collapse:collapse;width:100%;}")
print("    th,td{border:1px solid #ccc;padding:6px;text-align:left;font-family:monospace}")
print("    th{background:#f0f0f0}")
print("  </style>")
print("</head>")
print("<body>")
print("<h2>Переменные окружения CGI</h2>")

# Собираем и сортируем по имени (регистронезависимо)
items = sorted(os.environ.items(), key=lambda kv: kv[0].lower())

print("<table>")
print("  <thead><tr><th>Имя переменной</th><th>Значение</th></tr></thead>")
print("  <tbody>")
for name, value in items:
    # обезопасим вывод (экранируем HTML)
    safe_name = html.escape(name)
    safe_value = html.escape(value).replace("\n", "<br>")
    print(f"    <tr><td>{safe_name}</td><td>{safe_value}</td></tr>")
print("  </tbody>")
print("</table>")

print("</body></html>")
