import sqlite3 as sql
import flet as ft

#cursor.execute("CREATE TABLE IF NOT EXISTS Alunos (id INTEGER PRIMARY KEY AUTOINCREMENT, Nome text, , Email text)")
#cursor.execute("INSERT INTO Alunos (Nome, cpf, Email, telefone) VALUES ('jose', 15237509863, 'jose@gmail.com'08553443671)")
#cursor.execute("INSERT INTO Alunos (Nome, cpf, Email, telefone) VALUES ('isaac', 17346128937, 'isaac@gmail.com',12139063867)")
#cursor.execute("INSERT INTO Alunos (Nome, cpf, Email, telefone) VALUES ('pedro', 15352418940, 'pedro@gmail.com', 11993845184)")


#banco.commit()

#cursor.execute("SELECT * FROM Alunos")
#cursor.execute("SELECT * FROM Alunos WHERE id = 2")
#cursor.execute("UPDATE Alunos SET Nome = 'josé' WHERE id = 2")
#cursor.execute("DELETE FROM Alunos WHERE id = 3")
#page.add(nome,email,cpf,telefone,confirmar)
#ft.app(target=main)

def main (page:ft.Page):
    page.title = "Sistema de Cadastro"
    page.vertical_alignment = "center"
    page.horizontal_alignment = "center"
    page.window.width = 700
    page.window.height = 700
    page.bgcolor = "pink"

    def click(e):
        banco = sql.connect('Cadastro.db')
        cursor = banco.cursor()
        cursor.execute("CREATE TABLE  IF NOT EXISTS cadastro (nome TEXT NOT NULL,email TEXT NOT NULL, cpf INTEGER NOT NULL, telefone INTEGER NOT NULL)")
        nome1 = nome.value
        email1 = email.value
        cpf1 = cpf.value
        telefone1 = telefone.value
        cursor.execute("INSERT INTO cadastro (nome , email , cpf , telefone ) values (?, ?,?, ?)", (nome1, email1, cpf1, telefone1))
        banco.commit()
        print(f"nome é: {nome1}")
   
        if nome1 == "":
            page.open(ft.SnackBar(ft.Text("deu erro adicione o seu nome")))
            page.update()
        elif email =="":
            page.open(ft.SnackBar(ft.Text("deu erro adicione o seu email")))
            page.update()
        elif cpf =="":
            page.open(ft.SnackBar(ft.Text("deu erro adicione o seu cpf")))
            page.update()
        elif telefone1 =="": 
            page.open(ft.SnackBar(ft.Text("deu erro adicione o seu telefone")))
            page.update()
        else:
            page.open(ft.SnackBar(ft.Text("informações inseridas com sucesso")))
            cursor.execute("INSERT INTO cadastro(nome,email,cpf,telefone)VALUES( ?,?,?, ?)", (nome1, email1,cpf1,telefone1)) 
            page.open(ft.SnackBar(ft.Text("informações inseridas com sucesso")))
            page.update()
            banco.commit()

    nome = ft.TextField(label="Nome:",width=200)
    email = ft.TextField(label="email:",width=200)
    cpf = ft.TextField(label="cpf:",width=200)
    telefone = ft.TextField(label="telefone:",width=200)
    confirmar = ft.ElevatedButton("Cadastrar",width=200,bgcolor="green",color="white",on_click=click)
    page.add(nome,email,cpf,telefone,confirmar)

ft.app(target=main)

