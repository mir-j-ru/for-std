import sqlite3

con = sqlite3.connect("for_std_coc.db")
c = con.cursor()

c.execute("""CREATE TABLE IF NOT EXISTS coc(
    )""")

def test_std(name):
    c.execute("SELECT * FROM coc HERE name =?", (name)) 
    if c.fetchone():
       return False
    return True