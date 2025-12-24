import sys
import sqlite3
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QTableWidget, QTableWidgetItem, QInputDialog

DB = "dfh.db"


def db():
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute(
        "CREATE TABLE IF NOT EXISTS go (id INTEGER PRIMARY KEY AUTOINCREMENT, fio TEXT, post TEXT)")
    cur.execute("SELECT COUNT(*) FROM go")
    if cur.fetchone()[0] == 0:
        cur.execute("INSERT INTO go(fio, post) VALUES(?, ?)",
                    ("Adja Mamut", "Devoloper"),)
        con.commit()
    con.close()


class Emp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Emploe')
        self.resize(300, 200)

        self.l = QVBoxLayout(self)
        self.t = QTableWidget()
        self.t.setColumnCount(2)
        self.l.addWidget(self.t)

        self.btn_add = QPushButton("Принять на работу")
        self.l.addWidget(self.btn_add)
        self.btn_add.clicked.connect(self.add)

        db()
        self.load()

    def load(self):
        con = sqlite3.connect(DB)
        cur = con.cursor()
        rows = cur.execute("SELECT id, fio, post FROM go").fetchall()
        self.t.setRowCount(len(rows))
        for r, (id_, fio, post) in enumerate(rows):
            self.t.setItem(r, 0, QTableWidgetItem(fio))
            self.t.setItem(r, 1, QTableWidgetItem(post))

    def add(self):
        fio, ok1 = QInputDialog.getText(self, "ФИО", "ИМЯ ФАМИЛИЮ НАПИШИ:")
        if not ok1:
            return
        post, ok2 = QInputDialog.getText(
            self, 'Должность', "Должность писать:")
        if not ok2:
            return
        con = sqlite3.connect(DB)
        cur = con.cursor()
        cur.execute("INSERT INTO go(fio, post) VALUES(?, ?)", (fio, post))
        con.commit()
        con.close()
        self.load()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Emp()
    w.show()
    sys.exit(app.exec())
