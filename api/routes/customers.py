from flask import Blueprint, jsonify, request

from core.services.customers import CustomerService

customers_bp = Blueprint("customers", __name__, url_prefix="/customers")

_service = CustomerService()


@customers_bp.get("/")
def list_customers():
    return jsonify(_service.list_all()), 200


@customers_bp.get("/<customer_id>")
def get_customer(customer_id):
    customer = _service.get(customer_id)
    if customer is None:
        return jsonify({"error": "Customer not found"}), 404
    return jsonify(customer), 200


@customers_bp.post("/")
def create_customer():
    data = request.get_json()
    customer = _service.create(data)
    return jsonify(customer), 201


@customers_bp.delete("/<customer_id>")
def delete_customer(customer_id):
    deleted = _service.delete(customer_id)
    if not deleted:
        return jsonify({"error": "Customer not found"}), 404
    return jsonify({"deleted": customer_id}), 200
