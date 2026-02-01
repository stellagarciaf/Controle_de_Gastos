from flask import Flask, render_template, request, redirect
import mysql.connector
from collections import defaultdict

app = Flask(__name__)

# Conexão com o banco
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="*********.",
    database="conntrole_gastos"
)

MESES = {
    1: "Janeiro", 2: "Fevereiro", 3: "Março",
    4: "Abril", 5: "Maio", 6: "Junho",
    7: "Julho", 8: "Agosto", 9: "Setembro",
    10: "Outubro", 11: "Novembro", 12: "Dezembro"
}

@app.route("/", methods=["GET", "POST"])
def index():
    cursor = db.cursor(dictionary=True)

    # Inserção
    if request.method == "POST":
        data = request.form["data"]
        valor = request.form["valor"]
        descricao = request.form["descricao"]
        categoria = request.form["categoria"]

        cursor.execute("""
            INSERT INTO gastos (data, valor, descricao, categoria_id)
            VALUES (%s, %s, %s, %s)
        """, (data, valor, descricao, categoria))

        db.commit()
        return redirect("/")

    # 🔥 BUSCAR GASTOS (COM ID!!)
    cursor.execute("""
        SELECT 
            g.id,
            g.data,
            g.valor,
            g.descricao,
            c.nome AS categoria,
            YEAR(g.data) AS ano,
            MONTH(g.data) AS mes
        FROM gastos g
        JOIN categorias c ON g.categoria_id = c.id
        ORDER BY ano DESC, mes DESC, g.data DESC
    """)
    gastos = cursor.fetchall()

    # Organização Ano → Mês
    gastos_organizados = defaultdict(lambda: defaultdict(dict))

    for gasto in gastos:
        ano = gasto["ano"]
        mes = gasto["mes"]

        if "lista" not in gastos_organizados[ano].get(mes, {}):
            gastos_organizados[ano][mes] = {
                "total": 0,
                "lista": []
            }

        gastos_organizados[ano][mes]["total"] += float(gasto["valor"])
        gastos_organizados[ano][mes]["lista"].append(gasto)

    # Categorias
    cursor.execute("SELECT * FROM categorias")
    categorias = cursor.fetchall()

    return render_template(
        "index.html",
        gastos_organizados=gastos_organizados,
        meses_nome=MESES,
        categorias=categorias
    )

@app.route("/excluir/<int:id>")
def excluir_gasto(id):
    cursor = db.cursor()
    cursor.execute("DELETE FROM gastos WHERE id = %s", (id,))
    db.commit()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)

