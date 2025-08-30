from flask import Blueprint
#linea para que cada vez usemos app sepa que se usa flask

band_bp =Blueprint('band_bp',__name__)

@band_bp.route('/bands', methods=['GET'])

@app.route('/bands/<int:band_id>', methods=['GET'])

@app.route('/bands', methods=['POST'])

@app.route('/bands/<int:band_id>', methods=['PUT'])

@app.route('/bands/<int:band_id>', methods=['DELETE'])
