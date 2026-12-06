from flask import Flask, jsonify
from apis.routes import api_bp

def create_app():
    app = Flask(__name__)
    app.config["JSON_SORT_KEYS"] = False

    # Register Subscription Management REST API Blueprint
    app.register_blueprint(api_bp, url_prefix="/api/v1")

    @app.route("/", methods=["GET"])
    def index():
        return jsonify({
            "service": "Subscription Management System (SE PBL)",
            "status": "running",
            "modules": [
                "Authentication",
                "Customer Management",
                "Subscription Plan Management",
                "Payment & Billing Calculation",
                "Renewal & Cancellation",
                "Report Generation"
            ]
        }), 200

    return app

if __name__ == "__main__":
    application = create_app()
    application.run(host="0.0.0.0", port=5000, debug=True)
