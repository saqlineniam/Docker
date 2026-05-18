from flask import Flask, render_template_string, request

app = Flask(__name__)

# HTML template included directly for simplicity
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Math Multiplication Table</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f4f7f6; color: #333; }
        .container { max-width: 500px; background: white; padding: 25px; border-radius: 8px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); margin: auto; }
        h2 { text-align: center; color: #2c3e50; }
        .form-group { margin-bottom: 15px; }
        label { display: block; margin-bottom: 5px; font-weight: bold; }
        input[type="number"] { width: 100%; padding: 8px; border: 1px solid #ccc; border-radius: 4px; box-sizing: border-box; }
        button { width: 100%; padding: 10px; background-color: #3498db; color: white; border: none; border-radius: 4px; font-size: 16px; cursor: pointer; }
        button:hover { background-color: #2980b9; }
        table { width: 100%; margin-top: 20px; border-collapse: collapse; }
        th, td { padding: 10px; text-align: center; border-bottom: 1px solid #ddd; }
        th { background-color: #f2f2f2; }
        tr:hover { background-color: #f9f9f9; }
    </style>
</head>
<body>

<div class="container">
    <h2>Multiplication Table Generator</h2>
    
    <form method="POST">
        <div class="form-group">
            <label for="number">Enter Number:</label>
            <input type="number" id="number" name="number" required value="{{ number }}">
        </div>
        <div class="form-group">
            <label for="limit">Enter Range/Limit:</label>
            <input type="number" id="limit" name="limit" required value="{{ limit }}">
        </div>
        <button type="submit">Generate Table</button>
    </form>

    {% if table_data %}
    <h3>Table for {{ number }}</h3>
    <table>
        <thead>
            <tr>
                <th>Multiplier</th>
                <th>Result</th>
            </tr>
        </thead>
        <tbody>
            {% for row in table_data %}
            <tr>
                <td>{{ number }} &times; {{ row.i }}</td>
                <td><strong>{{ row.result }}</strong></td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
    {% endif %}
</div>

</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    table_data = []
    number = ''
    limit = ''
    
    if request.method == 'POST':
        try:
            # Get inputs from the form
            number = int(request.form.get('number'))
            limit = int(request.form.get('limit'))
            
            # Generate the mathematical table data
            for i in range(1, limit + 1):
                table_data.append({
                    'i': i,
                    'result': number * i
                })
        except (ValueError, TypeError):
            # Handles empty or invalid inputs gracefully
            pass

    return render_template_string(HTML_TEMPLATE, table_data=table_data, number=number, limit=limit)

if __name__ == '__main__':
    app.run(host ="0.0.0.0", debug=True)