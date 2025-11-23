from flask import Flask, render_template, request

app = Flask(__name__)

def analisar_respostas(decada, som, letra, batida):
     # Lógica de decisão expandida com mais artistas
    if decada == 5 and som == 5 and letra == 3 and batida == 4:
        return "Legião Urbana"
    elif decada == 4 and som == 3 and letra == 5 and batida == 3:
        return "Pitty"
    elif decada == 3 and som == 4 and letra == 4 and batida == 5:
        return "Shank"
    elif decada == 2 and som == 2 and letra == 2 and batida == 2:
        return "Barão Vermelho"
    elif decada == 1 and som == 1 and letra == 1 and batida == 1:
        return "Titãs"
    
    # Novas combinações adicionadas
    elif decada == 5 and som == 2 and letra == 2 and batida == 2:
        return "RPM"
    elif decada == 2 and som == 1 and letra == 1 and batida == 1:
        return "Paralamas do Sucesso"
    elif decada == 3 and som == 3 and letra == 3 and batida == 3:
        return "Fresno"
    elif decada == 4 and som == 1 and letra == 5 and batida == 1:
        return "Cpm 22"
    elif decada == 1 and som == 2 and letra == 2 and batida == 4:
        return "Engenheiros do Hawaii"
    elif decada == 5 and som == 1 and letra == 1 and batida == 1:
        return "Ultraje a Rigor"
    elif decada == 3 and som == 2 and letra == 5 and batida == 2:
        return "NX Zero"
    elif decada == 4 and som == 4 and letra == 4 and batida == 5:
        return "Raimundos"
    elif decada == 2 and som == 5 and letra == 3 and batida == 4:
        return "Capital Inicial"
    elif decada == 1 and som == 4 and letra == 4 and batida == 3:
        return "Ratos de Porão"
    elif decada == 5 and som == 3 and letra == 5 and batida == 3:
        return "Charlie Brown Jr."
    elif decada == 3 and som == 5 and letra == 2 and batida == 1:
        return "Jota Quest"
    elif decada == 4 and som == 2 and letra == 2 and batida == 4:
        return "Skank"
    elif decada == 2 and som == 3 and letra == 1 and batida == 3:
        return "Sepultura"
    
    # Combinações parciais (não precisam atender todos os critérios)
    elif som == 4 and batida == 5:
        return "Raimundos"
    elif letra == 3 and batida == 4:
        return "Legião Urbana"
    elif decada == 5 and letra == 2:
        return "RPM"
    elif som == 3 and batida == 3:
        return "Charlie Brown Jr."
    elif decada == 3 and som == 3:
        return "Fresno"
    elif letra == 1 and batida == 1:
        return "Titãs"
    elif decada == 2 and som == 2:
        return "Barão Vermelho"

    # categoria individual
    elif decada == 1:
        return "Titãs"
    elif decada == 2:
        return "Barão Vermelho"
    elif decada == 3:
        return "Fresno"
    elif decada == 4:
        return "Pitty"
    elif decada == 5:
        return "Legião Urbana"
    elif som == 1:
        return "Paralamas do Sucesso"
    elif som == 2:
        return "RPM"
    elif som == 3:
        return "Charlie Brown Jr."
    elif som == 4:
        return "Raimundos"
    elif som == 5:
        return "Jota Quest"
    else:
        return "Charlie Brown Jr. (banda versátil que agrada a todos!)"

@app.route('/')
def home():

    return render_template('index.html')

@app.route("/jogo")
def jogo():
    return render_template("jogo.html")

@app.route("/resultado", methods=['POST'])
def resultado():

    decada = int(request.form['decada'])
    som = int(request.form['som'])
    letra = int(request.form['letra'])
    batida = int(request.form['batida'])
    
    banda = analisar_respostas(decada, som, letra, batida)
    
    return render_template('resultado.html', 
                         banda=banda,
                         decada=decada,
                         som=som,
                         letra=letra,
                         batida=batida)

if __name__ == '__main__':
    app.run(debug = True)
