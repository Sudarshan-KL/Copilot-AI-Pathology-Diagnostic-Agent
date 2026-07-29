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

    interpretation = []

    combined_text = (
        microscopic + " " +
        staining + " " +
        marker + " " +
        cytology
    ).lower()

    # Breast pathology
    if "er positive" in combined_text or "pr positive" in combined_text:
        interpretation.append(
            "Hormone receptor positivity is reported. These findings may be associated with certain breast epithelial neoplasms and require clinicopathological correlation."
        )
        

    # Lung pathology
    if "ttf-1 positive" in combined_text or "napsin a positive" in combined_text:
        interpretation.append(
            "The immunohistochemistry profile may be compatible with a primary pulmonary epithelial lesion. Correlation with imaging and complete pathology review is recommended."
        )

    if "ck7 positive" in combined_text:
        interpretation.append(
            "CK7 positivity is noted and should be interpreted together with morphology and additional immunohistochemistry findings."
        )

    # Colon pathology
    if "ck20 positive" in combined_text or "cdx2 positive" in combined_text:
        interpretation.append(
            "The reported staining pattern may suggest colorectal epithelial differentiation and should be interpreted with the complete clinical picture."
        )

    # Prostate pathology
    if "psa elevated" in combined_text or "nkx3.1 positive" in combined_text:
        interpretation.append(
            "The marker profile may be associated with prostatic pathology and requires specialist pathological evaluation."
        )

    # Liver pathology
    if "afp elevated" in combined_text or "heppar-1 positive" in combined_text or "glypican-3 positive" in combined_text:
        interpretation.append(
            "The reported findings may be compatible with hepatocellular pathology and should be correlated with imaging and laboratory investigations."
        )

    # Microscopic findings
    if "adenocarcinoma" in combined_text:
        interpretation.append(
            "Adenocarcinoma-related microscopic features are described in the pathology report. Correlation with specimen site and histological grading is recommended."
        )

    if "carcinoma" in combined_text:
        interpretation.append(
            "Carcinoma-related pathological features are reported. Additional pathological evaluation is required before any definitive diagnosis."
        )

    if "malignant" in combined_text:
        interpretation.append(
            "Malignant-appearing cells are reported. Confirmation requires comprehensive pathological assessment."
        )

    if "atypia" in combined_text:
        interpretation.append(
            "Cellular atypia is described and may represent abnormal cellular changes requiring expert interpretation."
        )

    if "necrosis" in combined_text:
        interpretation.append(
            "Necrotic tissue is reported, which should be interpreted together with microscopic morphology and clinical findings."
        )

    if "anemia" in combined_text:
        interpretation.append(
            "CBC findings indicate anemia, which should be correlated with the patient's clinical condition."
        )

    if "leukocytosis" in combined_text:
        interpretation.append(
            "CBC findings demonstrate leukocytosis, which may indicate an associated inflammatory or pathological process."
        )

    if "thrombocytopenia" in combined_text:
        interpretation.append(
            "CBC findings demonstrate thrombocytopenia, requiring clinical correlation."
        )

    # Default interpretation
    if not interpretation:
        interpretation.append(
            "The reported pathology findings require expert correlation with complete clinical history, laboratory investigations, imaging findings, and additional pathology evaluation."
        )

    # -------------------------------
    # Dynamic Clarifying Questions
    # -------------------------------

    questions = []

    if not specimen:
        questions.append("- Please provide the specimen type.")

    if not site:
        questions.append("- Please provide the biopsy site.")

    if not microscopic:
        questions.append("- Microscopic findings are required.")

    if not staining:
        questions.append("- Immunohistochemistry or staining results are recommended.")

    if not marker:
        questions.append("- Tumor marker information was not provided.")

    if not cbc:
        questions.append("- CBC laboratory values were not provided.")

    if not cytology:
        questions.append("- Cytology findings are recommended.")

    questions.extend([
        "- Clinical history.",
        "- Imaging correlation.",
        "- Specimen adequacy.",
        "- Previous pathology reports (if available)."
    ])

    observation = f"""
==============================
PATHOLOGY AI DIAGNOSTIC REPORT
==============================

Pathology Observation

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

----------------------------------------
Possible Interpretation (Educational)
----------------------------------------

{"".join("- " + item + "\n" for item in interpretation)}

----------------------------------------
Additional Required Information
----------------------------------------

{"".join(question + "\n" for question in questions)}

----------------------------------------
AI Assistance
----------------------------------------

The AI system analyzed the supplied pathology information and generated structured educational observations based on the provided specimen details, microscopic findings, laboratory values, staining profile, tumor markers, and cytology information.

These observations are intended to support pathology education and clinical reasoning only.

----------------------------------------
Safety Disclaimer
----------------------------------------

• This AI system provides educational diagnostic assistance only.

• It does NOT provide a definitive medical diagnosis.

• All findings require correlation with clinical history, imaging studies, laboratory investigations, and complete pathological evaluation.

• Final diagnosis and treatment decisions must always be made by qualified pathologists and licensed healthcare professionals.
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