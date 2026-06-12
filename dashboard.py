from flask import Flask, render_template_string

app = Flask(__name__)


def read_file_or_default(path, default_message):
    try:
        with open(path) as file:
            content = file.read().strip()
            return content if content else default_message
    except FileNotFoundError:
        return default_message

HTML = """
<h1>Cyber Threat Dashboard</h1>

<h3>🚨 Alerts</h3>
<pre>
{{ alerts }}
</pre>

<h3>📊 Blocked IPs</h3>
<pre>
{{ blocked }}
</pre>
"""

@app.route("/")
def home():
    alerts = read_file_or_default("alerts.log", "No alerts yet")
    blocked = read_file_or_default("blocked_ips.log", "No blocked IPs yet")

    return render_template_string(
        HTML,
        alerts=alerts,
        blocked=blocked
    )

if __name__ == "__main__":
    app.run(debug=True)