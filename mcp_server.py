from flask import Flask, jsonify
import json


app = Flask(__name__)


@app.route("/mcp/pathology_cases", methods=["GET"])
def pathology_cases():


    with open("pathology_database.json") as file:

        data = json.load(file)



    return jsonify(data)




@app.route("/mcp/status", methods=["GET"])
def status():


    return jsonify({

        "server":"Dummy MCP Pathology Server",

        "status":"Connected",

        "resource":"Pathology Repository"

    })





if __name__=="__main__":


    app.run(

        host="0.0.0.0",

        port=5001,

        debug=True

    )