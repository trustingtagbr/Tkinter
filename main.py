import tkinter as tk

contas = [("lan", "123"), ("Alex", "456")]

janela = tk.Tk()
janela.title("Login")
janela.geometry("400x300")

# pagina de login, ou seja 1° página
pagina_login = tk.Frame(janela)
pagina_login.pack()

tk.Label(pagina_login, text="usuário").pack()
usuario_entry = tk.Entry(pagina_login)
usuario_entry.pack()

tk.Label(pagina_login, text="Senha").pack()
senha_entry = tk.Entry(pagina_login)
senha_entry.pack()


def login():
    usuario = usuario_entry.get()
    senha = senha_entry.get()
    if (usuario, senha) in contas:
        pagina_login.pack_forget()  # pack_forget, usado para retirar a imagem enviada atualmente
        pagina_sistema.pack()  # trazer a nova imagem, ou seja pagina_sistema
    else:
        mensagem_label["text"] = "Credenciais Incorretas"


tk.Button(pagina_login, text="Login", command=login).pack()

mensagem_label = tk.Label(pagina_login)
mensagem_label.pack()

# informações do pagina sistema
pagina_sistema = tk.Frame()
tk.Label(pagina_sistema, text="sabão").pack()


janela.mainloop()
