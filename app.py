from flask import Flask, jsonify
from flask_cors import CORS
import pandas as pd

app = Flask(__name__)
CORS(app)

EXCEL_FILE = "FTC-Mapping.xlsx"

@app.route('/api/msans')
def get_msans():

    df = pd.read_excel(EXCEL_FILE, engine='openpyxl')

    mapping = {}

    for _, row in df.iterrows():

        lea = str(row['LEA_CODE']).strip()
        ftc = str(row['FTC']).strip()
        total = str(row['Total']).strip()

        msan = f"{ftc}"

        groups = []

        if pd.notna(row['PSTN Team']):
            groups.append(str(row['PSTN Team']).strip())

        if pd.notna(row['LOS team']):
            groups.append(str(row['LOS team']).strip())

        mapping[msan] = groups

    return jsonify(mapping)

if __name__ == "__main__":
    app.run(debug=True)
