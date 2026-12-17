import sqlite3

con = sqlite3.connect("for_std_coc.db")
c = con.cursor()

c.execute("""CREATE TABLE IF NOT EXISTS coc(coc TEXT NOT NULL)""")

def test_std(name):
    c.execute("SELECT * FROM coc WHERE coc =?", (name,))
    if c.fetchone():
       return False
    return True

def add_coc(coc):
    c.execute("INSERT INTO coc(coc) VALUES (?) ", (coc,))
    con.commit()
    return c.lastrowid
