# Autor: Davy Santos
import customtkinter as ctk

# importar biblioteca de requisições 
import requests

# Função Consulta Cnpj
def consultar_cnpj():
    cnpj = entry_cnpj.get().strip()
    if cnpj:
        Resultado.configure("CNPJ Invalido")
        return

    try:
        url = f'https://api.opencnpj.org/{cnpj}'
        resposta = requests.get(url)
        dados = resposta.json()
     
        informacao = (
            f"CNPJ: {dados['cnpj\n']}",
            f'razão social: {dados["razao_social\n"]}',
            f'situacao cadastral: {dados["situacao_cadastral\n"]}',
        )
        Resultado.configure(text=informacao)
    except:
         Resultado.configure(text=f"Erro: {str(e)}")

# aparência da janela
ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('dark-blue')

window_cnpj = ctk.CTk()
window_cnpj.title('consulta CNPJ')
window_cnpj.geometry('800x600')


# Titulo da janela
titulo = ctk.CTkLabel(window_cnpj,
                        text='Consulta CNPJ',
                        font=('Arial',22),
                        text_color=('#ffc633'))
titulo.pack(pady=20)

# Entrada de dados do CNPJ
entry_cnpj = ctk.CTkEntry(window_cnpj, 
                            placeholder_text='Digite o CNPJ',
                            width=400, 
                            height=40,
                            corner_radius=12)
entry_cnpj.pack(pady=20)

# button
consultar = ctk.CTkButton(window_cnpj, 
                                  text='Consultar',
                                  width=200, 
                                  height=40,
                                  fg_color='#4285F4',
                                  hover_color='#34A853',
                                  command=consultar_cnpj)
                                  
consultar.pack(pady=20)
 

# Resultado
Resultado = ctk.CTkLabel(window_cnpj,
                        text='Resultado',
                        font=('Arial',22),
                        text_color=('#BFDBAD'))
Resultado.pack(pady=20)

window_cnpj.mainloop()  

