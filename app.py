
from flask import Flask, request, render_template_string

app = Flask(__name__)

users = []

HTML = '''
<h2>User Registration</h2>
<form method="post">
  Name: <input type="text" name="name"><br><br>
  Email: <input type="email" name="email"><br><br>
  <input type="submit" value="Register">
</form>
<ul>
{% for u in users %}
<li>{{u['name']}} - {{u['email']}}</li>
{% endfor %}
</ul>
'''

@app.route("/", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        users.append({
            "name": request.form["name"],
            "email": request.form["email"]
        })
    return render_template_string(HTML, users=users)

if __name__ == "__main__":
    app.run(debug=True)
