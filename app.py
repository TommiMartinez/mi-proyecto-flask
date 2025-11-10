from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
# 1. Configurar la URI de la base de datos
# 'sqlite:///nombre_de_archivo.db' crea un archivo local SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///mi_proyecto.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False # Recomendado para rendimiento

# 2. Inicializar SQLAlchemy
db = SQLAlchemy(app)