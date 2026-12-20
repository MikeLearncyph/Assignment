from flask import Flask, jsonify
import mysql.connector

app = Flask(__name__)

def get_airport(icao):
    connection = mysql.connector.connect(
        host='127.0.0.1',
        port=3306,
        database='flight_game',
        user='root',
        password='minhvu07f',
        autocommit=True
    )
    cursor = connection.cursor()
    sql = "SELECT ident, name, municipality FROM airport WHERE ident = %s"
    cursor.execute(sql, (icao,))
    result = cursor.fetchone()
    cursor.close()
    connection.close()
    return result

@app.route('/airport/<icao>')
def airport_info(icao):
    airport = get_airport(icao.upper())

    if airport is None:
        return jsonify({"error": "Airport not found"}), 404

    response = {
        "ICAO": airport[0],
        "Name": airport[1],
        "Location": airport[2]
    }
    return jsonify(response)

if __name__ == '__main__':
    app.run(use_reloader=True, host='127.0.0.1', port=5000)