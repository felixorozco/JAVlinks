from flask import Flask, jsonify, render_template, render_template_string,request
import requests
import re
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def extract_lnk(l):
  p = r"(?<=3D)\w+"
  if not re.findall(p, l):
    return "Invalid Link"
  f = re.findall(p, l)[0]
  w = re.search(r"([A-Za-z]+)(\d+)", f)
  if w:
       try:
            grupo_letras = w.group(1)
            grupo_numeros = w.group(2)
            return f"{grupo_letras.upper()}-{int(grupo_numeros):03d}"
       except:
            return "JAV code not found"
  else:
     return re.findall(p, l) 

def extraer_todos_enlaces(url_corta: str) -> list[str]:
    # Hacemos la petición siguiendo TODOS los redirects automáticamente
    p = r"3D[a-zA-Z]{3,}\d+"
    lnk = re.search(p, url_corta)
    if lnk:
       return lnk.group(0)
    try:
        respuesta = requests.get(
            url_corta,
            allow_redirects=True,          # muy importante
            timeout=12,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        respuesta.raise_for_status()       # lanza excepción si hay error 4xx/5xx
    except requests.RequestException as e:
           return "Invalid FANZA link"

    # URL final después de todos los redirects
    url_final = respuesta.url

    # Parseamos el HTML
    soup = BeautifulSoup(respuesta.text, "html.parser")

    enlaces = []

    # Buscamos todas las etiquetas <a> que tengan href
    for tag in soup.find_all("a", href=True):
        href = tag["href"].strip()

        # Convertimos enlaces relativos a absolutos
        enlace_absoluto = urljoin(url_final, href)

        # Opcional: filtrar solo http/https y evitar mailto:, tel:, javascript:, etc.
        if enlace_absoluto.startswith(("http://", "https://")):
            enlaces.append(enlace_absoluto)

    return enlaces

app = Flask(__name__)

@app.route("/", methods=["GET"])
#aqui
def hello_world():
    submitted_text = None
    return render_template('index.html', submitted_text=submitted_text)

@app.route("/procesar", methods=["POST"])
def procesar():
    submitted_text = request.form.get("user_text")
    try:
        links = extraer_todos_enlaces(submitted_text)
        if type(links)==list:
            for i, link in enumerate(links, 1):
            #print(f"{i:3d}. {link}")
                submitted_text = extract_lnk(link)
                if extract_lnk(link):
                   break
        else:
            submitted_text = extract_lnk(links)
    except Exception as e:
            submitted_text = f"Error: {str(e)}"
    return jsonify({
        "mensaje": f"{submitted_text}"
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
