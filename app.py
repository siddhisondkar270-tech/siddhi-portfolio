from flask import Flask 

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <body style="background:#0f172a;color:#fff;font-family:sans-serif;padding:50px;max-width:650px;margin:auto;">
         <h1 style="color:#38bdf8;">Siddhi Sondkar</h1>
         <h3>BCA (Hons) Student | Cloud & Python Developer</h3>
         <hr style="border-color:#334155;">
         <p><strong>Skills:</strong> Python, Flask, Microsoft Azure, Git & Github, HTML/CSS</p>
         <p><strong>Featured Project:</strong> Live Cloud Portfolio hosted on Azure App Service.</p>
         <p><a href="https://github.com/siddhisondkar270-tech" style="color:#38bdf8;">Visit My Github</a></p>
    </body>
    """
