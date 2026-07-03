#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Silvio Control Center Qt
=========================

Central de Controle do SilvioLinux — um painel gráfico único para reunir as
principais configurações do sistema (informações, aparência, rede, usuários,
software, atualizações, etc.) em uma interface moderna feita com PyQt5.

Autor: SilvioLinux Team
Licença: MIT
"""

import os
import sys
import platform
import subprocess
import shutil

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QListWidget, QListWidgetItem,
    QStackedWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QPushButton,
    QGridLayout, QGroupBox, QFormLayout, QComboBox, QCheckBox, QSlider,
    QLineEdit, QTableWidget, QTableWidgetItem, QHeaderView, QScrollArea,
    QMessageBox, QSizePolicy, QSpacerItem, QToolButton, QProgressBar
)
from PyQt5.QtGui import QIcon, QFont, QPixmap, QPalette, QColor
from PyQt5.QtCore import Qt, QSize

APP_NAME = "Silvio Control Center Qt"
APP_VERSION = "1.0.0"
ORG_NAME = "SilvioLinux"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ICON_PATH = os.path.join(BASE_DIR, "assets", "icons", "icon.png")

# ---------------------------------------------------------------------------
# Estilo (QSS) — tema escuro inspirado nas centrais de controle de distros
# ---------------------------------------------------------------------------
STYLE_SHEET = """
QMainWindow {
    background-color: #1e1f26;
}
QWidget#Sidebar {
    background-color: #181920;
    border-right: 1px solid #2b2d3a;
}
QListWidget {
    background-color: transparent;
    border: none;
    outline: none;
    font-size: 14px;
    color: #d7d9e0;
    padding-top: 10px;
}
QListWidget::item {
    padding: 12px 18px;
    border-radius: 8px;
    margin: 3px 10px;
}
QListWidget::item:selected {
    background-color: #4b3fd6;
    color: #ffffff;
}
QListWidget::item:hover:!selected {
    background-color: #262838;
}
QWidget#ContentArea {
    background-color: #1e1f26;
}
QLabel#PageTitle {
    font-size: 22px;
    font-weight: 600;
    color: #ffffff;
}
QLabel#PageSubtitle {
    font-size: 13px;
    color: #9a9cb0;
}
QGroupBox {
    background-color: #262838;
    border: 1px solid #333648;
    border-radius: 10px;
    margin-top: 14px;
    color: #d7d9e0;
    font-weight: 600;
    padding-top: 14px;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 14px;
    padding: 0 6px;
    color: #b9bcff;
}
QLabel {
    color: #d7d9e0;
}
QPushButton {
    background-color: #4b3fd6;
    color: #ffffff;
    border: none;
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: 600;
}
QPushButton:hover {
    background-color: #5c4ff0;
}
QPushButton:pressed {
    background-color: #3a30ad;
}
QPushButton#SecondaryButton {
    background-color: #333648;
    color: #d7d9e0;
}
QPushButton#SecondaryButton:hover {
    background-color: #3f4258;
}
QComboBox, QLineEdit {
    background-color: #1e1f26;
    border: 1px solid #333648;
    border-radius: 6px;
    padding: 6px 10px;
    color: #d7d9e0;
}
QCheckBox {
    color: #d7d9e0;
}
QSlider::groove:horizontal {
    height: 6px;
    background: #333648;
    border-radius: 3px;
}
QSlider::handle:horizontal {
    background: #4b3fd6;
    width: 16px;
    height: 16px;
    margin: -6px 0;
    border-radius: 8px;
}
QTableWidget {
    background-color: #262838;
    color: #d7d9e0;
    gridline-color: #333648;
    border: 1px solid #333648;
    border-radius: 8px;
}
QHeaderView::section {
    background-color: #1e1f26;
    color: #b9bcff;
    padding: 6px;
    border: none;
}
QProgressBar {
    background-color: #1e1f26;
    border: 1px solid #333648;
    border-radius: 6px;
    text-align: center;
    color: #d7d9e0;
}
QProgressBar::chunk {
    background-color: #4b3fd6;
    border-radius: 6px;
}
QScrollArea {
    border: none;
}
"""


def run_cmd(cmd):
    """Executa um comando shell e devolve a saída (ou string vazia em erro)."""
    try:
        return subprocess.check_output(cmd, shell=True, stderr=subprocess.DEVNULL).decode().strip()
    except Exception:
        return ""


def get_distro_name():
    try:
        with open("/etc/os-release") as f:
            data = dict(
                line.strip().split("=", 1)
                for line in f if "=" in line
            )
        name = data.get("PRETTY_NAME", "").strip('"')
        return name or "SilvioLinux"
    except Exception:
        return "SilvioLinux"


# ---------------------------------------------------------------------------
# Páginas
# ---------------------------------------------------------------------------
class BasePage(QWidget):
    """Página padrão com título, subtítulo e área rolável para o conteúdo."""

    def __init__(self, title, subtitle, icon_emoji=""):
        super().__init__()
        self.setObjectName("ContentArea")

        outer = QVBoxLayout(self)
        outer.setContentsMargins(30, 26, 30, 20)
        outer.setSpacing(14)

        header = QVBoxLayout()
        title_label = QLabel(f"{icon_emoji}  {title}" if icon_emoji else title)
        title_label.setObjectName("PageTitle")
        subtitle_label = QLabel(subtitle)
        subtitle_label.setObjectName("PageSubtitle")
        header.addWidget(title_label)
        header.addWidget(subtitle_label)
        outer.addLayout(header)

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("color: #2b2d3a;")
        outer.addWidget(line)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        self.content = QWidget()
        self.content_layout = QVBoxLayout(self.content)
        self.content_layout.setSpacing(16)
        self.content_layout.addStretch()
        scroll.setWidget(self.content)
        outer.addWidget(scroll)

    def add_group(self, group_box):
        # insere antes do stretch final
        self.content_layout.insertWidget(self.content_layout.count() - 1, group_box)


class SystemInfoPage(BasePage):
    def __init__(self):
        super().__init__(
            "Informações do Sistema",
            "Resumo do hardware e software da sua máquina.",
            "🖥️",
        )

        group = QGroupBox("Visão Geral")
        form = QFormLayout()
        form.setSpacing(10)

        form.addRow("Distribuição:", QLabel(get_distro_name()))
        form.addRow("Kernel:", QLabel(platform.release()))
        form.addRow("Arquitetura:", QLabel(platform.machine()))
        form.addRow("Processador:", QLabel(platform.processor() or "Não identificado"))
        form.addRow("Python:", QLabel(platform.python_version()))
        form.addRow("Hostname:", QLabel(platform.node()))

        group.setLayout(form)
        self.add_group(group)

        group2 = QGroupBox("Uso de Recursos (demonstrativo)")
        grid = QGridLayout()
        cpu_bar = QProgressBar()
        cpu_bar.setValue(37)
        mem_bar = QProgressBar()
        mem_bar.setValue(54)
        disk_bar = QProgressBar()
        disk_bar.setValue(68)
        grid.addWidget(QLabel("CPU"), 0, 0)
        grid.addWidget(cpu_bar, 0, 1)
        grid.addWidget(QLabel("Memória"), 1, 0)
        grid.addWidget(mem_bar, 1, 1)
        grid.addWidget(QLabel("Disco"), 2, 0)
        grid.addWidget(disk_bar, 2, 1)
        group2.setLayout(grid)
        self.add_group(group2)


class AppearancePage(BasePage):
    def __init__(self):
        super().__init__(
            "Aparência",
            "Personalize temas, ícones e fontes do SilvioLinux.",
            "🎨",
        )

        group = QGroupBox("Tema")
        form = QFormLayout()
        theme_combo = QComboBox()
        theme_combo.addItems(["Silvio Dark", "Silvio Light", "Alto Contraste"])
        icon_combo = QComboBox()
        icon_combo.addItems(["Papirus", "Numix", "Breeze", "Silvio-Icons"])
        font_combo = QComboBox()
        font_combo.addItems(["Noto Sans", "Ubuntu", "Fira Sans", "Cantarell"])
        form.addRow("Tema do sistema:", theme_combo)
        form.addRow("Pacote de ícones:", icon_combo)
        form.addRow("Fonte padrão:", font_combo)
        group.setLayout(form)
        self.add_group(group)

        group2 = QGroupBox("Efeitos")
        form2 = QFormLayout()
        anim_check = QCheckBox("Ativar animações de janelas")
        anim_check.setChecked(True)
        blur_check = QCheckBox("Ativar desfoque (blur) em painéis")
        transp_slider = QSlider(Qt.Horizontal)
        transp_slider.setValue(70)
        form2.addRow(anim_check)
        form2.addRow(blur_check)
        form2.addRow("Transparência:", transp_slider)
        group2.setLayout(form2)
        self.add_group(group2)


class NetworkPage(BasePage):
    def __init__(self):
        super().__init__(
            "Rede",
            "Gerencie conexões Wi-Fi, cabeadas e VPN.",
            "🌐",
        )

        group = QGroupBox("Conexões Disponíveis")
        table = QTableWidget(4, 3)
        table.setHorizontalHeaderLabels(["Rede", "Tipo", "Status"])
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.verticalHeader().setVisible(False)
        sample = [
            ("SilvioNet-5G", "Wi-Fi", "Conectado"),
            ("Ethernet", "Cabeada", "Disponível"),
            ("VPN-Escritorio", "VPN", "Desconectado"),
            ("Rede-Vizinho", "Wi-Fi", "Disponível"),
        ]
        for row, (nome, tipo, status) in enumerate(sample):
            table.setItem(row, 0, QTableWidgetItem(nome))
            table.setItem(row, 1, QTableWidgetItem(tipo))
            table.setItem(row, 2, QTableWidgetItem(status))
        layout = QVBoxLayout()
        layout.addWidget(table)
        group.setLayout(layout)
        self.add_group(group)

        group2 = QGroupBox("Ações")
        h = QHBoxLayout()
        btn_refresh = QPushButton("Atualizar Redes")
        btn_disconnect = QPushButton("Desconectar")
        btn_disconnect.setObjectName("SecondaryButton")
        h.addWidget(btn_refresh)
        h.addWidget(btn_disconnect)
        h.addStretch()
        group2.setLayout(h)
        self.add_group(group2)


class UsersPage(BasePage):
    def __init__(self):
        super().__init__(
            "Usuários",
            "Adicione, edite e gerencie contas do sistema.",
            "👤",
        )

        group = QGroupBox("Contas do Sistema")
        table = QTableWidget(3, 3)
        table.setHorizontalHeaderLabels(["Usuário", "Tipo", "Status"])
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.verticalHeader().setVisible(False)
        sample = [
            (os.environ.get("USER", "silvio"), "Administrador", "Ativo"),
            ("convidado", "Padrão", "Ativo"),
            ("backup", "Serviço", "Inativo"),
        ]
        for row, (nome, tipo, status) in enumerate(sample):
            table.setItem(row, 0, QTableWidgetItem(nome))
            table.setItem(row, 1, QTableWidgetItem(tipo))
            table.setItem(row, 2, QTableWidgetItem(status))
        v = QVBoxLayout()
        v.addWidget(table)
        group.setLayout(v)
        self.add_group(group)

        group2 = QGroupBox("Adicionar Usuário")
        form = QFormLayout()
        name_edit = QLineEdit()
        name_edit.setPlaceholderText("nome.usuario")
        type_combo = QComboBox()
        type_combo.addItems(["Padrão", "Administrador"])
        form.addRow("Nome de usuário:", name_edit)
        form.addRow("Tipo de conta:", type_combo)
        btn_add = QPushButton("Criar Usuário")
        form.addRow(btn_add)
        group2.setLayout(form)
        self.add_group(group2)


class SoftwarePage(BasePage):
    def __init__(self):
        super().__init__(
            "Software",
            "Instale, remova e atualize aplicativos do sistema.",
            "📦",
        )

        group = QGroupBox("Aplicativos Instalados")
        table = QTableWidget(5, 2)
        table.setHorizontalHeaderLabels(["Aplicativo", "Versão"])
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.verticalHeader().setVisible(False)
        sample = [
            ("Firefox", "128.0"),
            ("LibreOffice", "24.2"),
            ("GIMP", "2.10"),
            ("VLC", "3.0.20"),
            ("Silvio Control Center Qt", APP_VERSION),
        ]
        for row, (nome, versao) in enumerate(sample):
            table.setItem(row, 0, QTableWidgetItem(nome))
            table.setItem(row, 1, QTableWidgetItem(versao))
        v = QVBoxLayout()
        v.addWidget(table)
        group.setLayout(v)
        self.add_group(group)

        group2 = QGroupBox("Gerenciador de Pacotes")
        h = QHBoxLayout()
        search_edit = QLineEdit()
        search_edit.setPlaceholderText("Buscar pacote...")
        btn_search = QPushButton("Buscar")
        h.addWidget(search_edit)
        h.addWidget(btn_search)
        group2.setLayout(h)
        self.add_group(group2)


class UpdatesPage(BasePage):
    def __init__(self):
        super().__init__(
            "Atualizações",
            "Mantenha o SilvioLinux sempre atualizado e seguro.",
            "⬆️",
        )

        group = QGroupBox("Status")
        v = QVBoxLayout()
        status_label = QLabel("3 atualizações disponíveis (1 de segurança).")
        progress = QProgressBar()
        progress.setValue(0)
        btn_update = QPushButton("Atualizar Agora")
        v.addWidget(status_label)
        v.addWidget(progress)
        v.addWidget(btn_update)
        group.setLayout(v)
        self.add_group(group)

        group2 = QGroupBox("Preferências")
        form = QFormLayout()
        auto_check = QCheckBox("Verificar atualizações automaticamente")
        auto_check.setChecked(True)
        freq_combo = QComboBox()
        freq_combo.addItems(["Diariamente", "Semanalmente", "Mensalmente"])
        form.addRow(auto_check)
        form.addRow("Frequência:", freq_combo)
        group2.setLayout(form)
        self.add_group(group2)


class AboutPage(BasePage):
    def __init__(self):
        super().__init__(
            "Sobre",
            "Informações sobre o Silvio Control Center Qt.",
            "ℹ️",
        )

        group = QGroupBox(APP_NAME)
        v = QVBoxLayout()

        logo = QLabel()
        if os.path.exists(ICON_PATH):
            pix = QPixmap(ICON_PATH).scaled(96, 96, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            logo.setPixmap(pix)
        logo.setAlignment(Qt.AlignCenter)

        v.addWidget(logo)
        v.addWidget(QLabel(f"Versão: {APP_VERSION}"))
        v.addWidget(QLabel(f"Organização: {ORG_NAME}"))
        v.addWidget(QLabel("Licença: MIT"))
        v.addWidget(QLabel("Uma central de controle unificada, leve e moderna\n"
                            "para o SilvioLinux, construída com PyQt5."))
        group.setLayout(v)
        self.add_group(group)


# ---------------------------------------------------------------------------
# Janela principal
# ---------------------------------------------------------------------------
class SilvioControlCenter(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(APP_NAME)
        self.resize(980, 620)
        self.setMinimumSize(820, 540)
        if os.path.exists(ICON_PATH):
            self.setWindowIcon(QIcon(ICON_PATH))

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # --- Sidebar ---
        sidebar = QWidget()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(240)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(0, 0, 0, 0)

        brand = QLabel(f"  🐧 {ORG_NAME}\n  Control Center")
        brand.setStyleSheet(
            "color: #ffffff; font-size: 15px; font-weight: 700; padding: 18px 10px;"
        )
        sidebar_layout.addWidget(brand)

        self.menu_list = QListWidget()
        self.pages = [
            ("Sistema", SystemInfoPage()),
            ("Aparência", AppearancePage()),
            ("Rede", NetworkPage()),
            ("Usuários", UsersPage()),
            ("Software", SoftwarePage()),
            ("Atualizações", UpdatesPage()),
            ("Sobre", AboutPage()),
        ]
        icons_text = ["🖥️", "🎨", "🌐", "👤", "📦", "⬆️", "ℹ️"]
        for (label, _), emoji in zip(self.pages, icons_text):
            item = QListWidgetItem(f"  {emoji}   {label}")
            self.menu_list.addItem(item)

        sidebar_layout.addWidget(self.menu_list)
        sidebar_layout.addStretch()

        main_layout.addWidget(sidebar)

        # --- Stack de páginas ---
        self.stack = QStackedWidget()
        for _, page in self.pages:
            self.stack.addWidget(page)
        main_layout.addWidget(self.stack)

        self.menu_list.currentRowChanged.connect(self.stack.setCurrentIndex)
        self.menu_list.setCurrentRow(0)


def main():
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setOrganizationName(ORG_NAME)
    app.setStyleSheet(STYLE_SHEET)
    if os.path.exists(ICON_PATH):
        app.setWindowIcon(QIcon(ICON_PATH))

    window = SilvioControlCenter()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
