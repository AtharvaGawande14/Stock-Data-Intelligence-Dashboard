from flask import Flask, jsonify, request, render_template
from data import get_stock_data, process_data, get_summary

app = Flask(__name__)


# 🔹 Home route (MOVE THIS UP)
@app.route('/')
def home():
    return render_template('index.html')


# 🔹 1. List of companies
@app.route('/companies', methods=['GET'])
def companies():
    return jsonify(["INFY.NS", "TCS.NS", "RELIANCE.NS"])


# 🔹 2. Get last 30 days stock data
@app.route('/data/<symbol>', methods=['GET'])
def stock_data(symbol):
    try:
        df = get_stock_data(symbol)
        df = process_data(df)
        df = df.tail(30)
        return df.to_json(orient='records')
    except Exception as e:
        return jsonify({"error": str(e)})


# 🔹 3. Summary
@app.route('/summary/<symbol>', methods=['GET'])
def summary(symbol):
    try:
        df = get_stock_data(symbol)
        result = get_summary(df)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)})


# 🔹 4. Compare
@app.route('/compare', methods=['GET'])
def compare():
    try:
        symbol1 = request.args.get('symbol1')
        symbol2 = request.args.get('symbol2')

        df1 = get_stock_data(symbol1)
        df2 = get_stock_data(symbol2)

        result = {
            symbol1: float(df1['Close'].iloc[-1]),
            symbol2: float(df2['Close'].iloc[-1])
        }

        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)})


# 🔹 Run server (ALWAYS LAST)
if __name__ == '__main__':
    app.run(debug=True)