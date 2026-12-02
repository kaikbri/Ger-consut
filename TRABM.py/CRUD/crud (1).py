import tkinter as tk
import mysql.connector

# faz conexão mysql mas com o dbeaver proprio para lunux.
conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    # password="",  # senha removida antes de publicar no GitHub por seguraça 
    database="bdconsultas",
)
cursor = conexao.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS paciente (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    sus VARCHAR(20),
    sexo CHAR(1),
    idade INT,
    cpf VARCHAR(14)
)""")

cursor.execute("""CREATE TABLE IF NOT EXISTS medico (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    especialidade VARCHAR(60)
)""")

cursor.execute("""CREATE TABLE IF NOT EXISTS consulta (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_paciente INT NOT NULL,
    id_medico INT NOT NULL,
    data DATE,
    horario VARCHAR(8),
    observacao VARCHAR(200),
    status ENUM('agendada', 'faltou', 'ja atendida') DEFAULT 'agendada',
    FOREIGN KEY (id_paciente) REFERENCES paciente(id),
    FOREIGN KEY (id_medico) REFERENCES medico(id)
)""")
conexao.commit()


def tela_paciente():
    tela = tk.Toplevel(janela)
    tela.title("Pacientes")

    tk.Label(tela, text="ID").grid(row=0, column=0, padx=4, sticky="w")
    tk.Label(tela, text="Nome").grid(row=0, column=1, padx=4, sticky="w")
    tk.Label(tela, text="SUS").grid(row=0, column=2, padx=4, sticky="w")
    tk.Label(tela, text="Sexo").grid(row=0, column=3, padx=4, sticky="w")
    tk.Label(tela, text="Idade").grid(row=0, column=4, padx=4, sticky="w")
    tk.Label(tela, text="CPF").grid(row=0, column=5, padx=4, sticky="w")

    campo_id = tk.Entry(tela, width=6)
    campo_id.grid(row=1, column=0, padx=4)
    campo_nome = tk.Entry(tela, width=28)
    campo_nome.grid(row=1, column=1, padx=4)
    campo_sus = tk.Entry(tela, width=16)
    campo_sus.grid(row=1, column=2, padx=4)
    campo_sexo = tk.Entry(tela, width=6)
    campo_sexo.grid(row=1, column=3, padx=4)
    campo_idade = tk.Entry(tela, width=6)
    campo_idade.grid(row=1, column=4, padx=4)
    campo_cpf = tk.Entry(tela, width=16)
    campo_cpf.grid(row=1, column=5, padx=4)

    botoes = tk.Frame(tela)
    botoes.grid(row=2, column=0, columnspan=6, pady=8)

    caixa = tk.Text(tela, height=12, width=88)
    caixa.grid(row=3, column=0, columnspan=6, padx=8, pady=6)

    def listar():
        comando = f'SELECT * FROM paciente'
        cursor.execute(comando)


        resultado = cursor.fetchall()
        caixa.delete("1.0", tk.END)
        for x in resultado:
            caixa.insert(tk.END, f"ID {x[0]} | {x[1]} | SUS {x[2]} | {x[3]} | {x[4]} anos | CPF {x[5]}\n")

    def cadastrar():
        nome = campo_nome.get()
        sus = campo_sus.get()
        sexo = campo_sexo.get()
        idade = campo_idade.get()
        cpf = campo_cpf.get()
        comando = f'INSERT INTO paciente (nome, sus, sexo, idade, cpf) VALUES ("{nome}", "{sus}", "{sexo}", "{idade}", "{cpf}")'
        cursor.execute(comando)
        conexao.commit()
        listar()

    def atualizar():
        id_paciente = campo_id.get()
        nome = campo_nome.get()
        sus = campo_sus.get()
        sexo = campo_sexo.get()
        idade = campo_idade.get()
        cpf = campo_cpf.get()
        comando = f'UPDATE paciente SET nome = "{nome}", sus = "{sus}", sexo = "{sexo}", idade = "{idade}", cpf = "{cpf}" WHERE id = {id_paciente}'
        cursor.execute(comando)
        conexao.commit()
        listar()

    def excluir():
        id_paciente = campo_id.get()
        comando = f'DELETE FROM paciente WHERE id = "{id_paciente}"'
        cursor.execute(comando)
        conexao.commit()
        listar()

    tk.Button(botoes, text="Cadastrar", width=12, command=cadastrar).pack(side="left", padx=3)
    tk.Button(botoes, text="Atualizar", width=12, command=atualizar).pack(side="left", padx=3)
    tk.Button(botoes, text="Excluir", width=12, command=excluir).pack(side="left", padx=3)
    tk.Button(botoes, text="Listar", width=12, command=listar).pack(side="left", padx=3)

    listar()


def tela_medico():
    tela = tk.Toplevel(janela)
    tela.title("Médicos")

    tk.Label(tela, text="ID").grid(row=0, column=0, padx=4, sticky="w")
    tk.Label(tela, text="Nome").grid(row=0, column=1, padx=4, sticky="w")
    tk.Label(tela, text="Especialidade").grid(row=0, column=2, padx=4, sticky="w")

    campo_id = tk.Entry(tela, width=6)
    campo_id.grid(row=1, column=0, padx=4)
    campo_nome = tk.Entry(tela, width=30)
    campo_nome.grid(row=1, column=1, padx=4)
    campo_esp = tk.Entry(tela, width=24)
    campo_esp.grid(row=1, column=2, padx=4)

    botoes = tk.Frame(tela)
    botoes.grid(row=2, column=0, columnspan=3, pady=8)

    caixa = tk.Text(tela, height=10, width=70)
    caixa.grid(row=3, column=0, columnspan=3, padx=8, pady=6)

    def listar():
        comando = f'SELECT * FROM medico'
        cursor.execute(comando)
        resultado = cursor.fetchall()
        caixa.delete("1.0", tk.END)
        for x in resultado:
            caixa.insert(tk.END, f"ID {x[0]} | {x[1]} | {x[2]}\n")

    def cadastrar():
        nome = campo_nome.get()
        esp = campo_esp.get()
        comando = f'INSERT INTO medico (nome, especialidade) VALUES ("{nome}", "{esp}")'
        cursor.execute(comando)
        conexao.commit()
        listar()

    def atualizar():
        id_medico = campo_id.get()
        nome = campo_nome.get()
        esp = campo_esp.get()
        comando = f'UPDATE medico SET nome = "{nome}", especialidade = "{esp}" WHERE id = {id_medico}'
        cursor.execute(comando)
        conexao.commit()
        listar()

    def excluir():
        id_medico = campo_id.get()
        comando = f'DELETE FROM medico WHERE id = "{id_medico}"'
        cursor.execute(comando)
        conexao.commit()
        listar()

    tk.Button(botoes, text="Cadastrar", width=12, command=cadastrar).pack(side="left", padx=3)
    tk.Button(botoes, text="Atualizar", width=12, command=atualizar).pack(side="left", padx=3)
    tk.Button(botoes, text="Excluir", width=12, command=excluir).pack(side="left", padx=3)
    tk.Button(botoes, text="Listar", width=12, command=listar).pack(side="left", padx=3)

    listar()


def tela_consulta():
    tela = tk.Toplevel(janela)
    tela.title("Consultas")

    tk.Label(tela, text="ID").grid(row=0, column=0, padx=3, sticky="w")
    tk.Label(tela, text="Paciente").grid(row=0, column=1, padx=3, sticky="w")
    tk.Label(tela, text="Médico").grid(row=0, column=2, padx=3, sticky="w")
    tk.Label(tela, text="Data").grid(row=0, column=3, padx=3, sticky="w")
    tk.Label(tela, text="Horário").grid(row=0, column=4, padx=3, sticky="w")
    tk.Label(tela, text="Observação").grid(row=0, column=5, padx=3, sticky="w")
    tk.Label(tela, text="Status").grid(row=0, column=6, padx=3, sticky="w")

    campo_id = tk.Entry(tela, width=5)
    campo_id.grid(row=1, column=0, padx=3)
    campo_pac = tk.Entry(tela, width=8)
    campo_pac.grid(row=1, column=1, padx=3)
    campo_med = tk.Entry(tela, width=8)
    campo_med.grid(row=1, column=2, padx=3)
    campo_data = tk.Entry(tela, width=11)
    campo_data.grid(row=1, column=3, padx=3)
    campo_hora = tk.Entry(tela, width=7)
    campo_hora.grid(row=1, column=4, padx=3)
    campo_obs = tk.Entry(tela, width=28)
    campo_obs.grid(row=1, column=5, padx=3)
    campo_status = tk.Entry(tela, width=14)
    campo_status.grid(row=1, column=6, padx=3)

    botoes = tk.Frame(tela)
    botoes.grid(row=2, column=0, columnspan=7, pady=8)

    caixa = tk.Text(tela, height=12, width=92)
    caixa.grid(row=3, column=0, columnspan=7, padx=8, pady=6)

    def listar():
        comando = f'''SELECT c.id, c.id_paciente, p.nome, c.id_medico, m.nome, c.data, c.horario, c.observacao, c.status
                      FROM consulta c
                      JOIN paciente p ON p.id = c.id_paciente
                      JOIN medico m ON m.id = c.id_medico
                      ORDER BY c.id'''
        cursor.execute(comando)
        resultado = cursor.fetchall()
        caixa.delete("1.0", tk.END)
        for x in resultado:
            caixa.insert(tk.END, f"ID {x[0]} | paciente {x[2]} (ID {x[1]}) | médico {x[4]} (ID {x[3]}) | {x[5]} às {x[6]} | {x[7]} | {x[8]}\n")

    def ver_ids():
        caixa.delete("1.0", tk.END)
        comando = f'SELECT * FROM paciente'
        cursor.execute(comando)
        for x in cursor.fetchall():
            caixa.insert(tk.END, f"PACIENTE {x[0]} | {x[1]}\n")
        caixa.insert(tk.END, "\n")
        comando = f'SELECT * FROM medico'
        cursor.execute(comando)
        for x in cursor.fetchall():
            caixa.insert(tk.END, f"MÉDICO {x[0]} | {x[1]} | {x[2]}\n")

    def cadastrar():
        id_pac = campo_pac.get().strip()
        id_med = campo_med.get().strip()
        data = campo_data.get().strip()
        hora = campo_hora.get().strip()
        obs = campo_obs.get().strip()
        status = campo_status.get().strip() or "agendada"

        if "/" in data:
            partes = data.split("/")
            if len(partes) == 3:
                dia, mes, ano = partes
                data = f"{ano}-{mes}-{dia}"

        data_sql = f'"{data}"' if data else "NULL"
        comando = f'INSERT INTO consulta (id_paciente, id_medico, data, horario, observacao, status) VALUES ("{id_pac}", "{id_med}", {data_sql}, "{hora}", "{obs}", "{status}")'
        # print(comando)
        cursor.execute(comando)
        conexao.commit()
        listar()

    def atualizar():
        id_consulta = campo_id.get().strip()
        id_pac = campo_pac.get().strip()
        id_med = campo_med.get().strip()
        data = campo_data.get().strip()
        hora = campo_hora.get().strip()
        obs = campo_obs.get().strip()
        status = campo_status.get().strip() or "agendada"

        if "/" in data:
            partes = data.split("/")
            if len(partes) == 3:
                dia, mes, ano = partes
                data = f"{ano}-{mes}-{dia}"

        data_sql = f'"{data}"' if data else "NULL"
        comando = f'UPDATE consulta SET id_paciente = "{id_pac}", id_medico = "{id_med}", data = {data_sql}, horario = "{hora}", observacao = "{obs}", status = "{status}" WHERE id = {id_consulta}'
        cursor.execute(comando)
        conexao.commit()
        listar()

    def excluir():
        id_consulta = campo_id.get()
        comando = f'DELETE FROM consulta WHERE id = "{id_consulta}"'
        cursor.execute(comando)
        conexao.commit()
        listar()

    tk.Button(botoes, text="Cadastrar", width=12, command=cadastrar).pack(side="left", padx=3)
    tk.Button(botoes, text="Atualizar", width=12, command=atualizar).pack(side="left", padx=3)
    tk.Button(botoes, text="Excluir", width=12, command=excluir).pack(side="left", padx=3)
    tk.Button(botoes, text="Listar", width=12, command=listar).pack(side="left", padx=3)
    tk.Button(botoes, text="Ver IDs", width=10, command=ver_ids).pack(side="left", padx=3)

    ver_ids()


janela = tk.Tk()
janela.title("Consultório")

tk.Label(janela, text="O que você quer abrir?").pack(pady=12)
tk.Button(janela, text="Pacientes", width=20, command=tela_paciente).pack(pady=3)
tk.Button(janela, text="Médicos", width=20, command=tela_medico).pack(pady=3)
tk.Button(janela, text="Consultas", width=20, command=tela_consulta).pack(pady=3)
tk.Button(janela, text="Sair", width=20, command=janela.destroy).pack(pady=12)

janela.mainloop()
cursor.close()
conexao.close()
