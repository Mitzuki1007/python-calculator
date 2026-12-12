import base64

original_text = "Учебный проект"

# Кодируем строку в Base64
encoded_bytes = base64.b64encode(original_text.encode("utf-8"))
encoded_text = encoded_bytes.decode("ascii")

# Восстанавливаем исходную строку
decoded_bytes = base64.b64decode(encoded_text)
decoded_text = decoded_bytes.decode("utf-8")

print("Исходная строка:", original_text)
print("Base64:", encoded_text)
print("Восстановленная строка:", decoded_text)
