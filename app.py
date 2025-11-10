import airspeed
from flask import Flask, render_template_string, request

app = Flask(__name__)

@app.route("/")
def main():
    return "<h1>Welcome to the SSTI, RCE Challenge!</h1>\n<a href='/jinja2?data=test'>Jinja2</a>\n<a href='/airspeed?data=test'>Airspeed</a>\n<a href='/eval?data=1%2b1'>Eval</a>"

@app.route("/jinja2", methods=['GET', 'POST'])
def jinja_ssti():
    data = request.values.get("data", "test")
    return render_template_string(data)

@app.route("/airspeed", methods=['GET', 'POST'])
def airspeed_ssti():
    data = request.values.get("data", "test")
    return airspeed.Template(data).merge({})

@app.route("/eval", methods=['GET', 'POST'])
def eval_rce():
    data = request.values.get("data", "1%2b1")
    return str(eval(f"{data}"))


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000 )
