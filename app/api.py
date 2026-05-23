from flask import Flask, jsonify
from app.errors import CustomerNotFoundError, InvalidDataError
from app.routes.customers import customers_bp

app = Flask(__name__)

app.register_blueprint(customers_bp)

@app.errorhandler(CustomerNotFoundError)
def handle_customer_not_found(error):
    return jsonify({"error": str(error)}), 404


@app.errorhandler(InvalidDataError)
def handle_invalid_data(error):
    return jsonify({"error": str(error)}), 400


@app.errorhandler(Exception)
def handle_general_error(error):
    print (error)
    return jsonify({"error": "Error interno del servidor"}), 500

@app.route("/")
def home():
    return jsonify ({"message": "API funcionando"}), 200


if __name__ == "__main__":
    app.run(debug=True)