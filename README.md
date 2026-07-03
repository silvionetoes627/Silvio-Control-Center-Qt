# Silvio Control Center Qt

Central de Controle do **SilvioLinux** — um painel gráfico único, moderno e leve,
construído com **PyQt5**, para reunir as principais configurações do sistema:
informações de hardware, aparência, rede, usuários, software e atualizações.

![Preview](screenshots/preview.png)

## ✨ Recursos

- 🖥️ **Sistema** — informações de hardware, kernel, distro e uso de recursos.
- 🎨 **Aparência** — temas, ícones, fontes e efeitos visuais.
- 🌐 **Rede** — gerenciamento de conexões Wi-Fi, cabeadas e VPN.
- 👤 **Usuários** — criação e administração de contas do sistema.
- 📦 **Software** — aplicativos instalados e busca de pacotes.
- ⬆️ **Atualizações** — verificação e aplicação de atualizações do sistema.
- ℹ️ **Sobre** — informações sobre o próprio aplicativo.

## 📦 Instalação

### Via pip (após publicado no PyPI)

```bash
pip install silvio-control-center-qt
```

### A partir do código-fonte

```bash
git clone https://github.com/silviolinux/silvio-control-center-qt.git
cd silvio-control-center-qt
pip install -r requirements.txt
python3 silvio-control-center-qt.py
```

## 🚀 Executando

```bash
python3 silvio-control-center-qt.py
```

## 🖇️ Gerando um executável com PyInstaller

```bash
pip install pyinstaller
pyinstaller --onefile --windowed \
  --name silvio-control-center-qt \
  --icon assets/icons/icon.png \
  --add-data "assets:assets" \
  silvio-control-center-qt.py
```

O executável final ficará em `dist/silvio-control-center-qt`.

## 🖥️ Integração com o menu de aplicativos (.desktop)

Copie os arquivos para o sistema:

```bash
sudo cp silvio-control-center-qt.py /usr/local/bin/
sudo chmod +x /usr/local/bin/silvio-control-center-qt.py
sudo cp assets/icons/icon.png /usr/share/icons/hicolor/256x256/apps/icon.png
sudo cp silvio-control-center-qt.desktop /usr/share/applications/
```

## 📤 Publicando no PyPI

```bash
python3 setup.py sdist bdist_wheel
python3 -m twine upload dist/*
```

## 📄 Licença

Distribuído sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.
