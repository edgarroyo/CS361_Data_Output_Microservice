from flask import Flask, request, jsonify

app = Flask(__name__)


def format_data(data):
    """
    Convert structured data into a readable string.
    Values are preserved exactly as received.
    """
    lines = []
    lines.append("---------------------")

    lengths = []

    for key in data.keys():
        lengths.append(len(key))

    max_key_length = max(lengths)

    for key in sorted(data.keys()):
        value = data[key]
        
        if isinstance(value, list):
            list_items = ", ".join(str(item) for item in value)
            value_str = f"[{list_items}]"
        else:
            value_str = str(value)
    
        lines.append(f"{key:<{max_key_length}} : {value_str}")

    return "\n".join(lines)


def validate_request(data):
    """
    Validate incoming JSON input.
    Returns an error message string if invalid, otherwise None.
    """
    if data is None:
        return "Request body must be valid JSON."

    if not isinstance(data, dict):
        return "Request body must be a JSON object."

    if not data:
        return "Request body cannot be empty."

    if "numbers" not in data:
        return "Missing required key: 'numbers'."

    if not isinstance(data["numbers"], list):
        return "Field 'numbers' must be a list."

    for item in data["numbers"]:
        if not isinstance(item, (int, float)) or isinstance(item, bool):
            return "Field 'numbers' must contain only numeric values."

    return None


@app.route("/format", methods=["POST"])
def format_microservice():
    data = request.get_json(silent=True)

    error = validate_request(data)
    if error:
        return jsonify({"error": error}), 400

    formatted_output = format_data(data)

    return jsonify({
        "formatted_output": formatted_output
    }), 200


if __name__ == "__main__":
    app.run(debug=True, port=5002)