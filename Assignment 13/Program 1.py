from flask import Flask, jsonify
app = Flask(__name__)

def prime_mumber(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

@app.route('/prime_number/<int:number>')
def prime_check(number):
    result = {
        "Number": number,
        "IsPrime": prime_mumber(number),
    }
    return jsonify(result)

if __name__ == '__main__':
    app.run(use_reloader=True, host = '127.0.0.1', port = 5000)