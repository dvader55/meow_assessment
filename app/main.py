from flask import Flask, request, jsonify
import json
from accounts import Accounts


app = Flask(__name__)
accounts = Accounts()


@app.route("/health", methods=['GET'])
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/account/<account_no>", methods=['GET'])
def get_account_balance(account_no):
    try:
        status, code = accounts.get_account(account_no)
        return jsonify(status), code
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/account/<account_no>/history", methods=['GET'])
def get_transfer_history(account_no):
    try:
        status, code = accounts.get_transfer_history(account_no)
        return jsonify(status), code
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/create_account", methods=['PUT'])
def create_account():
    try:
        resp = request.json
        
        if not resp:
            return jsonify({"error": "Request body is required"}), 400
        
        name = resp.get("name")
        account_no = resp.get("account_no")
        amount = resp.get("amount")
        
        if not name or not account_no or amount is None:
            return jsonify({
                "error": "Missing required fields: name, account_no, amount"
            }), 400
        
        amount = int(amount)
        status, code = accounts.create_account(name, account_no, amount)
        
        return jsonify(status), code
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/transfer", methods=['POST'])
def transfer_amount():
    try:
        resp = request.json
        
        if not resp:
            return jsonify({"error": "Request body is required"}), 400
        
        from_account = resp.get("from_account")
        to_account = resp.get("to_account")
        amount = resp.get("amount")
        
        if not from_account or not to_account or amount is None:
            return jsonify({
                "error": "Missing required fields: from_account, to_account, amount"
            }), 400
        
        amount = int(amount)
        status, code = accounts.transfer_balance(from_account, to_account, amount)
        
        return jsonify(status), code
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
    

if __name__ == "__main__":
    app.run()