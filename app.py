from flask import Flask, request

app = Flask(__name__)

VERIFY_TOKEN = "EAFdhCBEBS8oBPC6OV3NBHDptkVz4GKOSBKdPgW59HCQDcEtjB6DfAZAmBmZAgW3ZCg9JFwxeZAQyCuZCQh0vkZAmLTlqGsjwwVN4VoAZCymPyIPkkO65OvItnxLnaT5lsNs2aRtjrZBTCKg8ckGLOIeWkyylRhVIUDw3jNN7GWGUR3BZCDC6mT5L0Sd7fcTbSQR5mZAIGEeWddnIy94x7oJWNzTIcpNXjle5VfXqSgElm8tPNU"  # همین رو تو فیسبوک هم میزاری

@app.route("/webhook", methods=["GET"])
def verify():
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        print("✅ وب‌هوک تایید شد توسط فیسبوک")
        return challenge, 200
    else:
        return "Error", 403

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    print("📩 رویداد جدید از فیسبوک:", data)

    try:
        for entry in data["entry"]:
            for change in entry["changes"]:
                if change["field"] == "feed":
                    value = change["value"]
                    if value["item"] == "comment":
                        comment_id = value.get("comment_id")
                        message = value.get("message")
                        print(f"💬 کامنت جدید: {message} (ID: {comment_id})")
    except Exception as e:
        print("⚠️ خطا در پردازش داده:", e)

    return "EVENT_RECEIVED", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
