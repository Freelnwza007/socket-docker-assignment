from flask import Flask, request, render_template_string
from markupsafe import escape
import socket

app = Flask(__name__)

form_html = """
<!doctype html>
<meta charset="utf-8">
<title>Send Message</title>
<h1>Send a message to the socket server</h1>
<form method="post">
  <textarea name="message"></textarea><br>
  <input type="submit" value="Send">
</form>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        message = request.form['message']
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as c:
            c.connect(('socket_server', 12345))
            c.sendall(message.encode('utf-8'))
            response = c.recv(1024).decode('utf-8', errors='replace')
        return (f"<meta charset='utf-8'><h1>Message sent:</h1><p>{escape(message)}</p>"
                f"<h2>Response from server:</h2><p>{escape(response)}</p>")
    return render_template_string(form_html)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)