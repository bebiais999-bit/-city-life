        send(chat, "🛒 Магазин скоро откроется!", MENU)

    elif text == "🏦 Банк":
        send(chat, "🏦 Добро пожаловать в банк!", MENU)

    elif text == "👥 Игроки":
        send(chat, "👥 Скоро здесь появится список игроков!", MENU)

    elif text == "🏆 Рейтинг":
        send(chat, "🏆 Рейтинг игроков скоро появится!", MENU)

    else:
        send(chat, "Выбери действие в меню.", MENU)


def polling():
    offset = 0
    while True:
        try:
            req = urllib.request.Request(
                URL + f"getUpdates?offset={offset}&timeout=30"
            )
            result = json.loads(
                urllib.request.urlopen(req, timeout=40).read()
            )
            for update in result.get("result", []):
                offset = update["update_id"] + 1
                msg = update.get("message")
                if msg and msg.get("text"):
                    handle(
                        msg["chat"]["id"],
                        msg["text"],
                        msg["from"].get("first_name", "Игрок")
                    )
        except Exception as e:
            print(e)
            time.sleep(5)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"CITY LIFE is running!")

    def log_message(self, *args):
        pass


threading.Thread(target=polling, daemon=True).start()

port = int(os.environ.get("PORT", 10000))
HTTPServer(("0.0.0.0", port), Handler).serve_forever()
