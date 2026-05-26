from flask import Flask, request, jsonify

app = Flask(__name__)

# 🔐 授权数据库（后面可以换成数据库）
LICENSE_KEYS = {
    "VIP-2026-001": True,
    "VIP-2026-888": True,
    "ADMIN-999": True
}

@app.route("/verify", methods=["POST"])
def verify():
    data = request.json
    key = data.get("key")

    if LICENSE_KEYS.get(key):
        return jsonify({
            "status": "ok",
            "msg": "activated"
        })
    else:
        return jsonify({
            "status": "fail",
            "msg": "invalid key"
        })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)