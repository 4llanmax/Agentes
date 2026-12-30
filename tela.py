#!/usr/bin/env python3
import os
import subprocess
import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QApplication, QFileDialog, QLabel, QMessageBox,
    QPushButton, QVBoxLayout, QWidget,
)

BASE = os.path.dirname(os.path.abspath(__file__))
PROJETOS = "/mnt/dados1/allan/Projetos"
AGENTES = [
    ("claude", "Claude", "Anthropic"),
    ("codex", "Codex", "OpenAI"),
    ("antigravity", "Antigravity", "Google"),
]


class Tela(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Agentes")
        self.setWindowIcon(QIcon(os.path.join(BASE, "icone.png")))
        self.setFixedWidth(360)

        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        layout.setContentsMargins(24, 24, 24, 24)

        titulo = QLabel("Escolha o agente")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(titulo)

        for chave, nome, empresa in AGENTES:
            botao = QPushButton(f"{nome}\n{empresa}")
            botao.setMinimumHeight(64)
            botao.setStyleSheet("font-size: 15px; padding: 10px;")
            botao.clicked.connect(lambda _, c=chave: self.escolher_pasta(c))
            layout.addWidget(botao)

    def escolher_pasta(self, agente):
        pasta = QFileDialog.getExistingDirectory(
            self, "Base do projeto", PROJETOS
        )
        if not pasta:
            return
        self.hide()
        resultado = subprocess.run(
            [os.path.join(BASE, "sessao"), agente, pasta]
        )
        if resultado.returncode != 0:
            QMessageBox.warning(
                self, "Agentes Isolados",
                "Essa pasta já está em uso em outra sessão:\n" + pasta,
            )
        self.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    tela = Tela()
    tela.show()
    sys.exit(app.exec())