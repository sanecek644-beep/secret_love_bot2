TELEGRAM SECRET BOT — телефонная установка

1) Создай репозиторий на GitHub и загрузи туда содержимое ZIP.
2) На render.com создай New > Web Service и подключи этот GitHub-репозиторий.
3) Build Command: pip install -r requirements.txt
   Start Command: gunicorn app:app
4) В Environment добавь:
   BOT_TOKEN = токен от @BotFather (не публикуй его)
   APP_URL = https://ИМЯ-ТВОЕГО-СЕРВИСА.onrender.com
5) После успешного Deploy открой в браузере:
   https://ИМЯ-ТВОЕГО-СЕРВИСА.onrender.com/setup
   Должен появиться ответ с "ok": true.
6) Открой своего Telegram-бота и отправь /start.

ВАЖНО:
- Токен вводится только в Environment на Render, не в GitHub и не в чат.
- Веб-приложение — стартовый шаблон. Текст сообщения можно поменять в static/index.html.
- Бесплатный Render может «засыпать» после простоя; первое открытие иногда занимает время.
