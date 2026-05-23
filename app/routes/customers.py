from flask import Blueprint, request, jsonify
from app.services.customers_service import (create_customer_service, 
                                            get_customer_by_email_service, 
                                            get_all_customers_service,
                                            get_customers_by_age_service,
                                            get_stats_service,
                                            update_customer_service,
                                            delete_customer_service)

customers_bp = Blueprint("customers", __name__)

@customers_bp.route("/customers", methods=["POST"])
def create_customer():
    data = request.json
    result = create_customer_service(data)
    return jsonify(result), 201

@customers_bp.route("/customers/email/<email>", methods=["GET"])
def get_customer_by_email_route(email):
    customer = get_customer_by_email_service(email)
    return jsonify(customer)

@customers_bp.route("/customers", methods=["GET"])
def get_customers():
    try:
        page = int(request.args.get("page", 1))
        limit = int(request.args.get("limit", 10))
    except ValueError:
        return jsonify({"error": "page y limit deben ser números"}), 400

    sort = request.args.get("sort", "id")
    order = request.args.get("order", "asc")

    name = request.args.get("name")
    min_age = request.args.get("min_age")
    max_age = request.args.get("max_age")

    result = get_all_customers_service(
        page,
        limit,
        sort,
        order,
        name,
        min_age,
        max_age
    )

    return jsonify(result), 200

@customers_bp.route("/customers/age/<int:age>", methods=["GET"])
def get_customers_by_age_route(age):
    result = get_customers_by_age_service(age)
    return jsonify(result)

@customers_bp.route("/stats", methods=["GET"])
def get_stats():
    result = get_stats_service()
    return jsonify(result)

@customers_bp.route("/customers/<int:customer_id>", methods=["PUT"])
def update_customer(customer_id):
    data = request.json

    result = update_customer_service(customer_id, data)

    return jsonify(result), 200

@customers_bp.route("/customers/<int:customer_id>", methods=["DELETE"])
def delete_customer_route(customer_id):

    result = delete_customer_service(customer_id)

    return jsonify(result), 200