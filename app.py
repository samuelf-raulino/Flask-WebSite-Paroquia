from flask import Flask,render_template,redirect,url_for,request,session,flash
from werkzeug.security import generate_password_hash,check_password_hash
app = Flask(__name__)
app.secret_key = "010101010101"
@app.route("/")
def red():
    return redirect("/home")

@app.route("/logout")
def logout():
    session["usuario"] = None
    return redirect("home")

@app.route("/home")
def home():
    return render_template("home.html",usuario=session.get("usuario"))

@app.route("/arquidiocese")
def arquidiocese():
    return render_template("arquidiocese.html",usuario=session.get("usuario"))

@app.route("/historia")
def historia():
    return render_template("historia.html",usuario=session.get("usuario"))

@app.route("/sobre")
def sobre():
    return render_template("sobre.html",usuario=session.get("usuario"))

@app.route("/eventos")
def eventos_():
    import sqlite3 
    conn = sqlite3.connect("eventos.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM eventos")
    eventos = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("eventos.html",eventos=eventos,usuario=session.get("usuario"))

@app.route("/evento")
def ev_red():
    return redirect("/evento/1")

@app.route("/bispo")
def bispo():
    return render_template("bispo.html",usuario=session.get("usuario"))

@app.route("/evento/<int:id>",methods=["GET","POST"])
def evento_(id):
    if request.method == "POST":
        session["imprevisto"] = request.form.get("imprevistos")
        session["id"] = request.form.get("id")
        return redirect("/imprevisto")
    import sqlite3 
    conn = sqlite3.connect("eventos.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM eventos WHERE id = ?",(id,)),0
    evento = cursor.fetchall()[0]
    cursor.close()
    conn.close()
    conn = sqlite3.connect("clero.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clero WHERE nome = ?",(session.get("usuario"),))
    clero = cursor.fetchall()
    if clero:
        clero = clero[0][1]
    else:
        clero = "nenhum"
    return render_template("evento.html",evento=evento,clero=clero,id=id)
@app.route("/imprevisto")
def imprevisto():
    import sqlite3 
    conn = sqlite3.connect("eventos.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE eventos SET imprevisto = ? WHERE id = ?",(session.get("imprevisto"),session.get("id")))
    conn.commit()
    return redirect("eventos")
@app.route("/adc_evento",methods=["GET","POST"])
def adc_evento():
    if request.method == "POST":
        titulo = request.form.get("titulo")
        pequena_descricao = request.form.get("pequena_descricao")
        descricao = request.form.get("descricao")
        data = request.form.get("data")
        imagem = request.form.get("imagem")
        import sqlite3 
        conn = sqlite3.connect("eventos.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO eventos (titulo,pequena_descricao,descricao,data,imagem) VALUES (?,?,?,?,?)",(titulo,pequena_descricao,descricao,data,imagem))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect("/eventos")
    return render_template("adc_evento.html",usuario=session.get("usuario"))

@app.route("/cadastro",methods=["GET","POST"])
def cadastro():
    if request.method == "POST":
        nome = request.form.get("nome")
        usuario = request.form.get("usuario")
        senha = request.form.get("senha")
        senha = generate_password_hash(senha)
        import sqlite3 
        conn = sqlite3.connect("usuarios.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO usuarios (nome,usuario,senha) VALUES (?,?,?)",(nome,usuario,senha))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect("/login")
    return render_template("cadastro.html",usuario=session.get("usuario"))

@app.route("/login",methods=["GET","POST"])
def login():
    if request.method == "POST":
        usuario = request.form.get("usuario")
        senha = request.form.get("senha")
        import sqlite3 
        conn = sqlite3.connect("usuarios.db") 
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Usuarios")
        usuarios = cursor.fetchall()
        ver_usuario = False 
        ver_senha = False
        if(usuarios != []):
            for verif_usuario in usuarios:
                if(verif_usuario[2] == usuario):
                    ver_usuario = True 
                    if(check_password_hash(verif_usuario[3],senha)):
                        ver_senha = True
        else:
            return "usuarios inexistentes"
        if(ver_usuario == True):
            if(ver_senha == True):
                if usuario == "ADMIN_JOHN":
                    session["usuario"] = "ADMIN_JOHN"
                else:
                    session["usuario"] = usuario
                return redirect("/home")
            else:
                return "senha incorreta"
        else:
            return "usuario inexistente"


        cursor.close()
        conn.close()
    return render_template("login.html",usuario=session.get("usuario"))

@app.route("/cadastro_clero",methods=["GET","POST"])
def cadastro_clero():
    if request.method == "POST":
        nome = request.form.get("nome")
        status = request.form.get("status")
        cpf = request.form.get("cpf")
        senha = request.form.get("senha")
        senha = generate_password_hash(senha)
        import sqlite3 
        conn = sqlite3.connect("clero.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO clero (nome,status,cpf,senha) VALUES (?,?,?,?)",(nome,status,cpf,senha))
        conn.commit()
        cursor.close()
        conn.close()
        flash("Clero cadastrado com sucesso","sucesso")
        return redirect("/cadastro_clero")
    return render_template("cadastro_clero.html",usuario=session.get("usuario"))

@app.route("/login_clero",methods=["GET","POST"])
def login_clero():
    if request.method == "POST":
        cpf = request.form.get("cpf")
        senha = request.form.get("senha")
        import sqlite3 
        conn = sqlite3.connect("clero.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM clero")
        usuarios = cursor.fetchall()
        ver_usuario = False 
        ver_senha = False
        if(usuarios != []):
            for verif_usuario in usuarios:
                if(verif_usuario[3] == cpf):
                    ver_usuario = True 
                    if(check_password_hash(verif_usuario[4],senha)):
                        session["usuario"] = verif_usuario[1]
                        ver_senha = True
        else:
            return "usuarios inexistentes"
        if(ver_usuario == True):
            if(ver_senha == True):
                return redirect("/home")
            else:
                return "senha incorreta"
        else:
            return "usuario inexistente"


        cursor.close()
        conn.close()
    return render_template("login_clero.html",usuario=session.get("usuario"))

@app.route("/adc_confissoes",methods=["GET","POST"])
def adc_confissoes():
    if request.method == "POST":
        dia = request.form.get("dia")
        status = request.form.get("status")
        clero = request.form.get("clero")
        horario = request.form.get("horario")
        import sqlite3 
        conn = sqlite3.connect("confissoes.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO confissoes (dia,status,clero,horario) VALUES (?,?,?,?)",(dia,status,clero,horario))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect("/confissoes")
    return render_template("adc_confissoes.html",usuario=session.get("usuario"))

@app.route("/confissoes",methods=["GET","POST"])
def confissoes():
    if request.method == "POST":
        clero = request.form.get("clero")
        id = request.form.get("id_confissao")
        padre_antigo = request.form.get("padre_antigo")
        import sqlite3 
        conn = sqlite3.connect("confissoes.db")
        cursor = conn.cursor()
        if padre_antigo:    
            cursor.execute("UPDATE confissoes SET clero = ? WHERE id = ?",("Sem Padre",id))
        else:
            cursor.execute("UPDATE confissoes SET clero = ? WHERE id = ?",(clero,id))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect("/confissoes")
    import sqlite3 
    conn = sqlite3.connect("confissoes.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM confissoes")
    confissoes = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("confissoes.html",confissoes=confissoes,padre=session.get("usuario"))

@app.route("/missas",methods=["GET","POST"])
def missas():
    if request.method == "POST":
        clero = request.form.get("clero")
        id = request.form.get("id_missa")
        padre_antigo = request.form.get("padre_antigo")
        import sqlite3 
        conn = sqlite3.connect("missas.db")
        cursor = conn.cursor()
        if padre_antigo:    
            cursor.execute("UPDATE missas SET clero = ? WHERE id = ?",("Sem Padre",id))
        else:
            cursor.execute("UPDATE missas SET clero = ? WHERE id = ?",(clero,id))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect("/missas")
    import sqlite3 
    conn = sqlite3.connect("missas.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM missas")
    missas = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("missas.html",missas=missas,padre=session.get("usuario"),usuario=session.get("usuario"))

@app.route("/adc_missa",methods=["GET","POST"])
def adc_missa():
    if request.method == "POST":
        dia = request.form.get("dia")
        status = request.form.get("status")
        clero = request.form.get("clero")
        horario = request.form.get("horario")
        evento = request.form.get("evento")
        import sqlite3 
        conn = sqlite3.connect("missas.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO missas (dia,status,clero,horario,evento) VALUES (?,?,?,?,?)",(dia,status,clero,horario,evento))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect("/missas")
    return render_template("adc_missa.html")
@app.route("/secretaria")
def secretaria():
    return render_template("secretaria.html",usuario=session.get("usuario"))
@app.route("/noticias")
def noticias():
    import sqlite3 
    conn = sqlite3.connect("noticias.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM noticias")
    noticias = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("noticias.html",noticias=noticias)
@app.route("/noticia/<int:id>")
def noticia(id):

    import sqlite3 
    conn = sqlite3.connect("noticias.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM noticias WHERE id = ?",(id,))
    noticia = cursor.fetchone()
    cursor.close()
    conn.close()
    conn = sqlite3.connect("clero.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clero WHERE nome = ?",())

    return render_template("noticia.html",noticia=noticia,padre=session.get("usuario"))
@app.route("/adc_noticia",methods=["GET","POST"])
def adc_noticia():
    if request.method == "POST":
        titulo = request.form.get("titulo")
        subtitulo = request.form.get("subtitulo")
        descricao = request.form.get("descricao")
        imagem = request.form.get("imagem")
        import sqlite3 
        conn = sqlite3.connect("noticias.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO noticias (titulo,subtitulo,descricao,imagem) VALUES (?,?,?,?)",(titulo,subtitulo,descricao,imagem))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect("/noticias")
    return render_template("adc_noticia.html")    
app.run(debug=True)