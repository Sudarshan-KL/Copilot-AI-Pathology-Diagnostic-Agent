from flask import Flask, render_template, request, jsonify
import requests


app = Flask(__name__)


# Dummy MCP Server URL
MCP_SERVER = "http://localhost:5001/mcp/pathology_cases"



@app.route("/")
def home():

    return render_template("index.html")





@app.route("/diagnose", methods=["POST"])
def diagnose():

    data = request.json


    # -------------------------------
    # MCP CASE RETRIEVAL
    # -------------------------------

    case_id = data.get("case_id","")


    if case_id:


        try:

            response = requests.get(MCP_SERVER)

            cases = response.json()


            selected_case = None


            for case in cases:

                if case["case_id"] == case_id:

                    selected_case = case

                    break



            if selected_case:


                specimen = selected_case["specimen_type"]

                site = selected_case["biopsy_site"]

                microscopic = selected_case["findings"]

                staining = selected_case["staining"]

                marker = selected_case["tumor_marker"]

                cbc = selected_case["cbc"]

                cytology = selected_case["cytology"]



            else:


                return jsonify({

                    "result":
                    "No pathology case found for the provided Case ID."

                })



        except Exception as e:


            return jsonify({

                "result":
                "Unable to connect with MCP pathology repository."

            })



    else:


        # -------------------------------
        # MANUAL PATHOLOGY INPUT
        # -------------------------------


        specimen = data.get("specimen","")

        site = data.get("site","")

        microscopic = data.get("microscopic","")

        staining = data.get("staining","")

        marker = data.get("marker","")

        cbc = data.get("cbc","")

        cytology = data.get("cytology","")






    # -------------------------------
    # AI STRUCTURED RESPONSE
    # -------------------------------


    observation = f"""

Pathology Observation:


Specimen:

{specimen}



Biopsy Site:

{site}



Microscopic Findings:

{microscopic}



Staining:

{staining}



CBC:

{cbc}



Tumor Marker:

{marker}



Cytology:

{cytology}





Possible Interpretation:


The reported pathology findings require expert correlation with complete clinical information, laboratory investigations, imaging findings, and additional pathology evaluation.


The observations may represent possible pathological changes but do not confirm a diagnosis.





Additional Required Information:


- Clinical history

- Imaging correlation

- Specimen adequacy

- Additional immunohistochemistry panel

- Relevant laboratory investigations





AI Assistance:


The AI system has organized the provided pathology information into structured observations for educational review.





Safety Disclaimer:


This AI system provides educational diagnostic assistance only.


It does not provide a final diagnosis.


Final diagnosis and clinical decisions must be performed by qualified pathologists and healthcare professionals.

"""


    return jsonify({

        "result": observation

    })







# MCP connection test route

@app.route("/mcp")
def mcp():


    try:

        response = requests.get(MCP_SERVER)


        return jsonify({

            "status":"MCP Server Connected",

            "data":response.json()

        })


    except:


        return jsonify({

            "status":"MCP Server Connection Failed"

        })







if __name__=="__main__":


    app.run(

        debug=True,

        port=5000

    )