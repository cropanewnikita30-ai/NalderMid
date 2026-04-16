from flask import Flask, jsonify, request, Blueprint

from NalderMid import Nelder, parse_expression

api_bp = Blueprint('api', __name__)

function = "x^2+y^2+3"
penaltyFunktions = []


@api_bp.route('/function', methods=['GET'])
def get_function():
    return jsonify(function+"\n")

@api_bp.route('/penaltyFunktions', methods=['GET'])
def get_penaltyFunktions():
    if penaltyFunktions != []:
        answer = ""
        for penaltyFunktion in penaltyFunktions:
            answer += penaltyFunktion + "\n"
        return jsonify(answer)
    return jsonify("Функции штрафа не заданы\n")


@api_bp.route('/function', methods=['POST'])
def new_function():
    global function
    newFunction = request.get_json()

    if not newFunction:
        return jsonify("error: JSON body is required\n"), 400
    function = newFunction

    return jsonify(function+"\n")

@api_bp.route('/penaltyFunktions', methods=['POST'])
def add_penaltyFunktion():
    global penaltyFunktions
    info = request.get_json()
    newPenaltyFunktion = info[0]
    command = info[1]
    print(newPenaltyFunktion)
    print(command)

    if not newPenaltyFunktion:
        return jsonify("error: JSON body is required\n"), 400
    if newPenaltyFunktion == "None":
        penaltyFunktions = []
    elif command != "new":
        penaltyFunktions.append(newPenaltyFunktion)
    else:
        penaltyFunktions = [newPenaltyFunktion]
    print(penaltyFunktions)
    if penaltyFunktions != []:
        answer = ""
        for penaltyFunktion in penaltyFunktions:
            answer += penaltyFunktion + "\n"
        print(answer)
        return jsonify(answer)
    return jsonify("Функции штрафа обнулены\n")


@api_bp.route('/Nelder', methods=['GET'])
def get_Neldel():
    X0 = [float(x) for x in request.args.get("X0").split(',')]
    eps = float(request.args.get("eps"))
    Functions = [parse_expression(function)]
    for penaltyFunktion in penaltyFunktions:
        Functions.append(parse_expression(penaltyFunktion))
    return jsonify(Nelder(Functions,X0,eps))


def create_app():
    app = Flask(__name__)
    app.register_blueprint(api_bp, url_prefix='/api')

    @app.errorhandler(404)
    def not_found(error):
        return jsonify("error: Not found\n"), 404

    @app.errorhandler(500)
    def internal_error(error):
        return jsonify("error: Internal server error\n"), 500

    return app


app = create_app()

if __name__ == '__main__':
    app.run(debug=True)