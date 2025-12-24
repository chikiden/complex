import sys
import sqlite3
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QPushButton
from PyQt6.QtWidgets import QInputDialog
DB = "simple.db"


def init_db():
    c = sqlite3.connect(DB).cursor()
    c.execute("CREATE TABLE IF NOT EXISTS cart(id INTEGER PRIMARY KEY, name TEXT)")
    c.execute("SELECT COUNT(*) FROM cart")
    if c.fetchone()[0] == 0:
        c.executemany("INSERT INTO cart(name) VALUES(?)", [
            ("Яблоко",), ("Хлеб",)])
        c.connection.commit()
    c.connection.close()


class W(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Корзина")
        self.resize(300, 200)
        self.l = QVBoxLayout(self)
        self.t = QTableWidget()
        self.t.setColumnCount(2)
        self.t.setHorizontalHeaderLabels(["Название", ""])
        self.t.cellDoubleClicked.connect(self.edit_item)
        self.l.addWidget(self.t)

        # кнопка добавления
        self.add_btn = QPushButton("Добавить")
        self.add_btn.clicked.connect(self.add_item)
        self.l.addWidget(self.add_btn)

        init_db()
        self.load()

    def edit_item(self, row, col):
        if col == 1:
            return
        item = self.t.item(row, 0)
        text, ok = QInputDialog.getText(
            self, "Изменить предмет", "Название:", text=item.text())
        if ok:
            name = text.strip()
            if name:
                id_ = self.row_to_id[row]
                conn = sqlite3.connect(DB)
                cur = conn.cursor()
                cur.execute("UPDATE cart SET name=? WHERE id=?", (name, id_))
                conn.commit()
                conn.close()
                self.load()

    def load(self):
        conn = sqlite3.connect(DB)
        cur = conn.cursor()
        rows = cur.execute("SELECT id,name FROM cart").fetchall()
        conn.close()
        self.t.setRowCount(len(rows))
        self.row_to_id = {}
        for r, (id_, name) in enumerate(rows):
            self.row_to_id[r] = id_
            self.t.setItem(r, 0, QTableWidgetItem(name))
            btn = QPushButton("X")
            btn.id = id_
            btn.clicked.connect(lambda _, b=btn: self.delete(b.id))
            self.t.setCellWidget(r, 1, btn)

    def add_item(self):
        text, ok = QInputDialog.getText(self, "Добавить предмет", "Название:")
        if ok:
            name = text.strip()
            if name:
                conn = sqlite3.connect(DB)
                cur = conn.cursor()
                cur.execute("INSERT INTO cart(name) VALUES(?)", (name,))
                conn.commit()
                conn.close()
                self.load()

    def delete(self, id_):
        conn = sqlite3.connect(DB)
        cur = conn.cursor()
        cur.execute("DELETE FROM cart WHERE id=?", (id_,))
        conn.commit()
        conn.close()
        self.load()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = W()
    w.show()
    sys.exit(app.exec())
