import sys
import sqlite3
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QTableWidget, QTableWidgetItem

DB = "fds.db"


def db():
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute(
        "CREATE TABLE IF NOT EXISTS aye (id INTEGER PRIMARY KEY, name TEXT)")
    cur.execute("SELECT COUNT(*) FROM aye")
    if cur.fetchone()[0] == 0:
        cur.executemany("INSERT INTO aye(name) VALUES(?)",
                        [("Apple",), ("GRusha",)])
        con.commit()
    con.close()


class Trash(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Trash")
        self.resize(300, 200)

        self.l = QVBoxLayout(self)
        self.t = QTableWidget()
        self.t.setColumnCount(2)

        self.l.addWidget(self.t)
        db()
        self.load()

    def load(self):
        con = sqlite3.connect(DB)
        cur = con.cursor()
        rows = cur.execute("SELECT id, name FROM aye").fetchall()
        self.t.setRowCount(len(rows))
        for r, (id_, name) in enumerate(rows):
            self.t.setItem(r, 0, QTableWidgetItem(name))
            btn = QPushButton("X")
            btn.id = id_
            btn.clicked.connect(lambda _, b=btn: self.delete(b.id))
            self.t.setCellWidget(r, 1, btn)

    def delete(self, id_):
        con = sqlite3.connect(DB)
        cur = con.cursor()
        cur.execute("DELETE FROM aye WHERE id=?", (id_,))
        con.commit()
        con.close()
        self.load()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Trash()
    w.show()
    sys.exit(app.exec())
