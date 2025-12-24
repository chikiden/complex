import sys
import sqlite3
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QTableWidget, QTableWidgetItem, QInputDialog

DB = "fds.db"


def db():
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute(
        "CREATE TABLE IF NOT EXISTS aye (id INTEGER PRIMARY KEY, fio TEXT, post TEXT)")
    cur.execute("SELECT COUNT(*) FROM aye")
    if cur.fetchone()[0] == 0:
        cur.executemany("INSERT INTO aye(fio, post) VALUES(?, ?)",
                        [("Montale", "1000"), ("JPG", "6000")])
        con.commit()
    con.close()


class Trash(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Trash")
        self.resize(500, 500)

        self.l = QVBoxLayout(self)
        self.t = QTableWidget()
        self.t.setColumnCount(2)
        self.t.cellDoubleClicked.connect(self.edit)
        self.t.setHorizontalHeaderLabels(["товар", "цена"])
        self.l.addWidget(self.t)
        db()
        self.load()

    def load(self):
        con = sqlite3.connect(DB)
        cur = con.cursor()
        rows = cur.execute("SELECT id, fio, post FROM aye").fetchall()
        self.row_to_id = {}
        self.t.setRowCount(len(rows))
        for r, (id_, fio, post) in enumerate(rows):
            self.row_to_id[r] = id_
            self.t.setItem(r, 0, QTableWidgetItem(fio))
            self.t.setItem(r, 1, QTableWidgetItem(post))

    def edit(self, row, col):
        if col == 0:
            return
        item = self.t.item(row, 1)
        text, ok = QInputDialog.getText(
            self, "Изменить сотрудника", "ФИО:", text=item.text())
        if ok:
            price = text.strip()
            if price:
                if_ = self.row_to_id[row]
                con = sqlite3.connect(DB)
                cur = con.cursor()
                cur.execute("UPDATE aye SET post=? WHERE id=?", (price, if_))
                con.commit()
                con.close()
                self.load()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Trash()
    w.show()
    sys.exit(app.exec())
