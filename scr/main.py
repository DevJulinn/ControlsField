import subprocess
import config
import atexit

def adb(cmd):
    resultado = subprocess.run(
        [config.ADB] + cmd.split(),
        stdout=True,
        text=True
    )
    if resultado.stderr:
        print("ERRO:", resultado.stderr)
        input("Pressione Enter para Sair:")
    return (resultado.stdout or "").strip()

adb("disconnect")
adb("kill-server")
adb("start-server")

print(f"""
\n
 ██████╗ ██████╗ ███╗   ██╗████████╗██████╗  ██████╗ ██╗     ███████╗    ███████╗██╗███████╗██╗     ██████╗ 
██╔════╝██╔═══██╗████╗  ██║╚══██╔══╝██╔══██╗██╔═══██╗██║     ██╔════╝    ██╔════╝██║██╔════╝██║     ██╔══██╗
██║     ██║   ██║██╔██╗ ██║   ██║   ██████╔╝██║   ██║██║     ███████╗    █████╗  ██║█████╗  ██║     ██║  ██║
██║     ██║   ██║██║╚██╗██║   ██║   ██╔══██╗██║   ██║██║     ╚════██║    ██╔══╝  ██║██╔══╝  ██║     ██║  ██║
╚██████╗╚██████╔╝██║ ╚████║   ██║   ██║  ██║╚██████╔╝███████╗███████║    ██║     ██║███████╗███████╗██████╔╝
 ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚══════╝    ╚═╝     ╚═╝╚══════╝╚══════╝╚═════╝ 
                                             Versão {config.APP_VERSION} - {config.APP_BUILD}
\n                                                                                                        
""")
print("Tela de Conexão")
ip = input("Digite o IP do Celular:\n> ")
cod = input("Digite a Porta de Pareamento:\n> ")
print('\nPareando...')
print(adb(f"pair {ip}:{cod}\n"))
port = input("Digite a Porta do Celular:\n> ")
print('\nConectando...')
subprocess.run([config.ADB, "disconnect"], capture_output=True)
print(adb(f"connect {ip}:{port}\n"))

disp = f"{ip}:{port}"

def adb_device(cmd):
    resultado = subprocess.run(
        [config.ADB, "-s", disp] + cmd.split(),
        capture_output=True,
        text=True
    )

    if resultado.returncode != 0:
        print("ERRO:", resultado.stderr)

    return resultado.stdout.strip()

import os

os.system("cls")
print(f"""
\n
 ██████╗ ██████╗ ███╗   ██╗████████╗██████╗  ██████╗ ██╗     ███████╗    ███████╗██╗███████╗██╗     ██████╗ 
██╔════╝██╔═══██╗████╗  ██║╚══██╔══╝██╔══██╗██╔═══██╗██║     ██╔════╝    ██╔════╝██║██╔════╝██║     ██╔══██╗
██║     ██║   ██║██╔██╗ ██║   ██║   ██████╔╝██║   ██║██║     ███████╗    █████╗  ██║█████╗  ██║     ██║  ██║
██║     ██║   ██║██║╚██╗██║   ██║   ██╔══██╗██║   ██║██║     ╚════██║    ██╔══╝  ██║██╔══╝  ██║     ██║  ██║
╚██████╗╚██████╔╝██║ ╚████║   ██║   ██║  ██║╚██████╔╝███████╗███████║    ██║     ██║███████╗███████╗██████╔╝
 ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚══════╝    ╚═╝     ╚═╝╚══════╝╚══════╝╚═════╝ 
\n
""")
print("Status: Conectado\n")
print(adb(f"devices\n"))



modelo = adb_device("shell getprop ro.product.model")

def espelhar():
    subprocess.Popen(
        [
            config.SCRCPY,
            "-s", disp,
            "--window-title", modelo
        ]
    )

from tkinter import filedialog

def arq():
    arquivo = filedialog.askopenfilename(
        title="Enviar Arquivo"
    )

    adb_device(f"push {arquivo} /storage/emulated/0/Documents")

import re
import customtkinter as ctk

app = ctk.CTk()
app.title(f"Controls Field | v{config.APP_VERSION} - {config.APP_BUILD}")
app.geometry("750x470")
app.configure(fg_color="#182A21")
app.resizable(False, False)
app.iconbitmap(config.ICON)

main = ctk.CTkFrame(
    app,
    width=730,
    height=800,
    fg_color="#233e2d",
    border_width=2,
    border_color="black"
)
main.pack(pady=5, padx=5, fill="both", expand=True)

from PIL import Image

imagem = ctk.CTkImage(
    light_image=Image.open(config.PNG),
    dark_image=Image.open(config.PNG),
    size=(100, 100),
)

img = ctk.CTkLabel(
    main,
    image=imagem,
    text="",
    fg_color="transparent",
)
img.pack(anchor="center", pady=5)


title = ctk.CTkLabel(
    main,
    text="CONTROLS FIELD",
    font=("Share Tech Mono", 64)
)
title.pack(anchor="center", pady=10)

model = ctk.CTkLabel(
    main,
    text=modelo
)
model.pack(anchor="center", pady=5)

bateria = ctk.CTkProgressBar(
    main,
    width=300,
    mode="determinate"
)
bateria.pack(anchor="center", pady=5)

porcentagem = ctk.CTkLabel(
    main,
    text="--%",
    font=("Times New Roman", 32)
)
porcentagem.pack(anchor="center", pady=5)

esp = ctk.CTkButton(
    main,
    text="📲 Espelhar Tela",
    fg_color="#1f5b3b",
    hover_color="#123522",
    width=200,
    height=100,
    font=("Arial", 18),
    command=espelhar
)
esp.pack(side="left", anchor="center", padx=10, pady=5)

ta = ctk.CTkButton(
    main,
    text="🗂️ Transferir Arquivos",
    fg_color="#1f5b3b",
    hover_color="#123522",
    width=200,
    height=100,
    font=("Arial", 18),
    command=arq
)
ta.pack(side="left", anchor="center", padx=10, pady=5)

cmdadb = ctk.CTkButton(
    main,
    text=">_ Usar ADB",
    fg_color="#1f5b3b",
    hover_color="#123522",
    width=200,
    height=100,
    font=("Arial", 18),
    state="disabled",
)
cmdadb.pack(side="left", anchor="center", padx=10, pady=5)

import sys

exitp = ctk.CTkButton(
    main,
    text="❌",
    fg_color="#1f5b3b",
    hover_color="#123522",
    width=100,
    height=50,
    font=("Arial", 18),
    command=sys.exit
)

exitp.pack(side="right", anchor="center", padx=10, pady=5)

def getbattery():
    resultado = adb_device("shell dumpsys battery")

    bat = re.search(r"level: (\d+)", resultado)

    if bat:
        return int(bat.group(1))
    else:
        return 0

def updatebattery():
    battery = getbattery()
    app.after(1000, updatebattery)
    porcentagem.configure(text=f"{battery}%")
    bateria.set(battery / 100)

def disconectar():
    subprocess.run(
        [config.ADB, "disconnect"],
        capture_output=True,
        text=True,
    )

atexit.register(disconectar)

updatebattery()
app.mainloop()