#Importando o biblioteca tkinter para criar a interface gráfica do validador de senhas
import tkinter as vl

#importando a biblioteca hashlib que gera hashs aleatórios para proteger a senha do usuário
import hashlib

#importando a biblioteca secrets que gera códigos aleatórios para proteger a senha do usuário
import secrets

#Criação da janela principal do validador de senhas, definindo o título e o tamanho da janela
janela = vl.Tk() 
janela.title("Validador de Senhas")
janela.geometry("420x420") 
#label e entry para o usuário/senha, com o parâmetro show="*" para ocultar os caracteres digitados na senha
label_usuario = vl.Label(janela, text="Digite seu usuário:")
label_usuario.pack()
entry_usuario = vl.Entry(janela)
entry_usuario.pack() 
label_senha = vl.Label(janela, text="Digite sua senha:")
label_senha.pack()
entry_senha = vl.Entry(janela, show="*")
entry_senha.pack() 
entry_registro_usuario = vl.Entry(janela)
label_senha_registro = vl.Label(janela, text="Digite sua senha para registro:")
label_registro = vl.Label(janela, text="Digite seu usuário para registro:")
label_senha_registro = vl.Label(janela, text="Digite sua senha para registro:")
entry_senha_registro = vl.Entry(janela, show="*")
label_aviso_senha = vl.Label(janela, wraplength=380, text="A senha deve ter pelo menos 10 caracteres, incluir letras minúsculas, números e não conter espaços.")

#criação de um label para exibir mensagens de erro ou sucesso, com wraplength para quebrar a linha caso a mensagem seja muito longa
label = vl.Label(janela, wraplength=380, text="")
label.pack()
label_codigo = vl.Label(janela, text="Digite o código de acesso:")
entry_codigo = vl.Entry(janela)
tela_registro_aberta = False 

#Todo o processo de validação da senha digitada pelo usuário é feito na função check_password, que verifica se a senha atende aos critérios
def check_password():
     global codigo_gerado
     codigo_gerado = secrets.token_hex(3)
     usuário = entry_usuario.get().strip().lower()
     senha = entry_senha.get()
     hash = hashlib.sha256(senha.encode("utf-8")).hexdigest() 
     Acesso_ok = False 

     try:
        with open("usuarios.txt", "r", encoding="utf-8") as arquivo:
            
            for linha in arquivo:
                usuario_existente, hash_existente = linha.strip().split(":")
                if usuario_existente.lower() == usuário and hash_existente == hash:
                    Acesso_ok = True
                    label_codigo.pack()
                    entry_codigo.pack()
                    seg_button.pack()
                    label.config(text=f"Bem vindo, {usuário}! Código de acesso: {codigo_gerado}") 
                    button.pack_forget()
                    label_usuario.pack_forget()
                    label_senha.pack_forget()
                    entry_usuario.pack_forget()
                    entry_senha.pack_forget()
                    ter_button.pack_forget()

                    break

            if not Acesso_ok:
                label.config(text="Usuário ou senha inválidos! tente novamente.")
    
                
     except FileNotFoundError:
        label.config(text="Usuário ou senha inválidos! tente novamente.")
            
        
     

     entry_senha.delete(0, vl.END)
     entry_usuario.delete(0, vl.END)

#def confirmar_codigo() é responsável por verificar se o código de acesso digitado pelo usuário corresponde ao código esperado. Se corresponder, uma mensagem de sucesso é exibida; caso contrário, uma mensagem de erro é exibida.
def confirmar_codigo():
    global codigo_gerado
    codigo_digitado = entry_codigo.get()
    
    
    if codigo_digitado == codigo_gerado:
        label_usuario.pack_forget()
        label_senha.pack_forget()
        entry_usuario.pack_forget()
        entry_senha.pack_forget()
        label_codigo.pack_forget()
        entry_codigo.pack_forget()
        seg_button.pack_forget()
        with open("secreto.txt", "r", encoding="utf-8") as arquivo:mensagem = arquivo.read()
        label.config(text=f"Código de acesso confirmado! \n\n {mensagem}")
    else:
        label.config(text="Código de acesso incorreto! Acesso negado.")
        quad_button.pack()
        
    
    entry_codigo.delete(0, vl.END)

def registrar_usuario(): 
    global tela_registro_aberta 

    if not tela_registro_aberta:
        tela_registro_aberta = True
        label_usuario.pack_forget()
        label_senha.pack_forget()
        entry_usuario.pack_forget()
        entry_senha.pack_forget()
        label_codigo.pack_forget()
        entry_codigo.pack_forget()
        button.pack_forget()
        ter_button.pack_forget()
        label_registro.pack()
        entry_registro_usuario.pack()
        label_senha_registro.pack()
        entry_senha_registro.pack() 
        label_aviso_senha.pack()
        ter_button.pack(pady=5)
        ter_button.config(text="Registrar", command=registrar_usuario)
        tela_registro_aberta = True
        return

    
    usuario_registro = entry_registro_usuario.get() .strip()
    senha_registro = entry_senha_registro.get()
    if not usuario_registro: 
        label.config(text="Usuário inválido! O usuário não pode estar vazio.")
        return
    usuarios_existentes = []
    try:
        with open("usuarios.txt","r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                usuario_existente = linha.split(":")[0].strip().lower()
                usuarios_existentes.append(usuario_existente)
    except FileNotFoundError:
        pass

    if usuario_registro.lower() in usuarios_existentes:
        label.config(text="Usuário já existe! Escolha outro nome de usuário.")
        return

    tem_tamanho = len(senha_registro) >= 10
    tem_minuscula = any(character.islower() for character in senha_registro)
    tem_numero = any(character.isdigit() for character in senha_registro)
    nao_tem_espaco = not any(character.isspace() for character in senha_registro)

    if tem_tamanho and tem_minuscula and tem_numero and nao_tem_espaco:
        hash = hashlib.sha256(senha_registro.encode("utf-8")).hexdigest()
        with open("usuarios.txt", "a", encoding="utf-8") as arquivo:
            arquivo.write(f"{usuario_registro}:{hash}\n")
        label.config(text="Usuário registrado com sucesso!")
        label_registro.pack_forget()
        entry_registro_usuario.pack_forget()
        label_senha_registro.pack_forget()
        entry_senha_registro.pack_forget()
        ter_button.pack_forget()
        label_usuario.pack()
        entry_usuario.pack()
        label_senha.pack()
        entry_senha.pack()
        button.pack()
        ter_button.pack()
        tela_registro_aberta = False
    else:
        label.config(text="Senha inválida! A senha deve ter pelo menos 10 caracteres, incluir letras minúsculas, números e não conter espaços.")

    entry_registro_usuario.delete(0, vl.END)
    entry_senha_registro.delete(0, vl.END)

def resetar_interface():
    global tela_registro_aberta
    tela_registro_aberta = False
    label_usuario.pack()
    entry_usuario.pack()
    label_senha.pack()
    entry_senha.pack()
    button.pack()
    ter_button.pack()
    label_registro.pack_forget()
    entry_registro_usuario.pack_forget()
    label_senha_registro.pack_forget()
    entry_senha_registro.pack_forget()
    quad_button.pack_forget()
    label_codigo.pack_forget()
    entry_codigo.pack_forget()
    seg_button.pack_forget()


#botao que chama a função check_password quando clicado, exibindo a mensagem de sucesso ou erro no label

button = vl.Button(janela, text="Entrar", command=check_password)
button.pack()
seg_button = vl.Button(janela, text="Confirmar Código", command=confirmar_codigo)

ter_button = vl.Button(janela, text="Registre-se", command=registrar_usuario)
ter_button.pack()
quad_button = vl.Button(janela, text="Voltar", command=resetar_interface)

janela.mainloop()          