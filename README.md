<img src="iconpng.png" width="300" height="300">

# ControlsField 🛡️

O **ControlsField** é um Software que conecta o seu Smartphone **Android** ao seu Computador **Windows** 📲

`v1.0 Alpha - build 1`: Atualmente, você consegue **espelhar a tela do smartphone no seu monitor** e **transferir arquivos do Computador para `/storage/emulated/0/Documents` no Android** via **Depuração Wifi**

### Como Conectar? 🛜

O ControlsField **se conecta ao seu Dispositivo Android através da Depuração WiFi**, que é um recurso do Android que **permite conectar o celular ao computador sem usar um Cabo USB para enviar comandos/arquivos, instalar aplicativos ou testar sistemas** 🗃️

Para conectar seu dispositivo móvel ao seu computador, é necessário ativar a depuração WiFi. Mas como posso ativá-la? Simples:

- Entre nas configurações do seu dispositivo.
- Procure por uma opção chamada "Sobre o telefone" ou "Sistema"
- Vá para "Informações de Software" ou "Número da Versão"
- Clique 7 vezes em "Número de Compilação" ou "Número da Versão"
- Volte para a tela Inicial e Procure por "Opções do Desenvolvedor", em alguns aparelhos, as Opções do Desenvolvedor podem ficar na Aba Sistema

Pronto! Você ativou as `Opções do Desenvolvedor`! 🛠️

Agora para ativar a `Depuração por WiFi`, entre na Aba "Opções do Desenvolvedor" e procure por "Depuração por Wi-Fi", ative a chave ao lado e depois clique em cima da opção.

se tudo estiver certo, agora você está na tela Depuração por Wi-Fi.

Clique em **`Parear o dispositivo com um código de pareamento`**, abaixo do código destacado geralmente em Negrito, terá algumas informações de Endereço IP e porta, geralmente apresentadas assim:

### 123.456.789.00:12345
IP:PORTA

**Copie o seu endereço IP na tela do ControlsField** e **pressione Enter**, depois, **copie a porta do lado direito** (separado pelos `":"`) **e pressione Enter novamente**, o ControlsField irá pedir o **Código de pareamento** (o código em negrito citado antes), **copie o código no ControlsField e pressione Enter**

> [!CAUTION]
> Tome Cuidado! não compartilhe o seu endereço IP e Porta com ningúem!

após isto, a janela fechará automaticamente, e o ControlsField pedirá a porta do celular, que ainda na aba `Depuração por Wi-Fi`, ficará em uma janela assim:

> Nome do Dispositivo
> Samsung Galaxy A15
> ㅤ
> Endereço IP e porta
> 123.456.789.00:`12345`

**copie a porta no ControlsField e pressione Enter**, se tudo estiver certo, ControlsField se conectará sem problemas ao seu Smartphone Android e uma Janela aparecerá na Tela.

### Como Usar? 📃

Atualmente, na versão mais recente (v1.0 Alpha - Build 1) é possível **apenas transferir arquivos do Computador para o Celular, Ver o Modelo do Celular, Consultar a Bateria atual do Smartphone e Espelhar a tela do aparelho no Monitor do seu Computador.**



Na janela aberta após se conectar, use os botões `📲 Espelhar Tela` e `🗂️ Transferir Arquivos` para utilizar o software, informações como o modelo e a bateria, aparecem na tela.

### Créditos 💼

Software feito por Júlio Cézar Campos de Marins.

Utiliza Softwares como: `Plataform Tools` e `SCRCPY`

<a href="https://developer.android.com/tools/releases/platform-tools">Baixar Plataform Tools</a>

<a href="https://github.com/Genymobile/scrcpy/releases">Baixar SCRCPY</a>
