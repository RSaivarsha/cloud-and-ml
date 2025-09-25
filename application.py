from flask import Flask
application = Flask(__name__)

@application.get("/")
def hi():
    return "Hello from Azure App Service via GitHub"
