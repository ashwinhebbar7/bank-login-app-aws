from flask import Flask, render_template, request, redirect, url_for
import requests

app = Flask(__name__)

# Example: Fetch some config or code snippet from GitHub repo
def fetch_github_file(owner, repo, path, branch="main"):
    """
    Fetch a file content from GitHub repo using GitHub API.
    """
    url = f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{path}"
    response = requests.get(url)
    if response.status_code == 200:
        return response.text
    else:
        return None

# For demo, hardcoded user credentials
USERS = {
    "user1": "password123",
    "admin": "adminpass"
}

@app.route('/', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # Validate user
        if username in USERS and USERS[username] == password:
            # On successful login, fetch some code/config from GitHub
            # For example, fetch a README.md from a public repo
            code_snippet = fetch_github_file("octocat", "Hello-World", "README")
            return f"<h1>Welcome {username}!</h1><pre>{code_snippet}</pre>"
        else:
            error = "Invalid username or password."

    return render_template('login.html', error=error)

if __name__ == '__main__':
    app.run(debug=True)

