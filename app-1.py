from flask import Flask, request, jsonify

app = Flask(__name__)

expenses = []

@app.route('/expenses', methods=['GET'])
def get_expenses():
    return jsonify(expenses)

@app.route('/expenses', methods=['POST'])
def add_expense():
    try:
        data = request.get_json()
        if not data.get('title') or not data.get('amount'):
            return jsonify({"error": "Title and amount required"}), 400
        expenses.append(data)
        print(f"Added: {data}")  # This is logging
        return jsonify({"message": "Expense added", "data": data}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/expenses/<int:id>', methods=['DELETE'])
def delete_expense(id):
    if id < len(expenses):
        expenses.pop(id)
        return jsonify({"message": "Deleted"})
    return jsonify({"error": "Not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)