import sqlite3

conn = sqlite3.connect('ironwood.db')

cursor = conn.cursor()

class dataPlayer():
    def __init__(self, db_path:str):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()

    def insert(self, table:str, data):
        if isinstance(data, dict):
            data = [data]

        for array in data:
            keys = array.keys()

            columns = ", ".join(keys)
            value_keys = ", ".join(':' + k for k in keys)

            print(f"INSERT OR REPLACE INTO {table}({columns}) VALUES ({value_keys})", array)
            
            print(f"""INSERT OR REPLACE INTO {table}({columns})
                                    VALUES ({value_keys})
                                """, array)
            
            self.cursor.execute(f"""INSERT OR REPLACE INTO {table}({columns})
                                    VALUES ({value_keys})
                                """, array)

        self.conn.commit()

    def create_table(self, command):
        """
        CAUTION: YOU NEED TO KNOW HOW TO SET UP TABLES ALREADY FOR THIS!

        All you need to do is type in your command and you are done. 
        Heres an example of an actual command:\n
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL
        )"""

        
        self.cursor.execute(command)
        self.conn.commit()
        print("completed")

    def select(self, table:str, where:dict = None, ):
        """Giving you the option to select your table in the database, \n
        and finally the condition statement (if empty it will just return whats been selected)"""
        
        if not where:
            self.cursor.execute(f"""SELECT * FROM {table}""")
        else:
            clause = []
            values = []

            for key, value in where.items():
                if isinstance(value, tuple):
                    operator, val = value
                    clause.append(f'{key} {operator} ?')
                    values.append(val)
                else:
                    clause.append(f'{key} = ?')
                    values.append(value)

            clause = " AND ".join(clause)
            self.cursor.execute(f"""
                                    SELECT * FROM {table} 
                                    WHERE {clause};
                                """, values)

        results = self.cursor.fetchall()
        print("Results: ", results)
        results = [dict(row) for row in results]
        return results
    def update(self, table:str, where:dict, data:dict):
        """
        Hunts down the specific data you need and updates it right then and there with the conditions you set:\n\n
        An Example:
            "products",
            where={"id": 7},
            data={"quantity": 25}
        """
        data_key = data.keys()
        data_clause = ", ".join(f'{k} = ?' for k in data_key)
        data_values = tuple(data.values())

        where_key = where.keys() 
        where_clause =" AND ".join(f'{k} = ?' for k in where_key)
        where_values = tuple(where.values()) 
        all_values = data_values + where_values

        
        self.cursor.execute(f"""
                                UPDATE {table}
                                Set {data_clause}
                                WHERE {where_clause};
                            """, all_values)
        self.conn.commit()
            

    def delete(self, table:str, where:dict = None):
        
        if not where:
            self.cursor.execute(f"DROP TABLE IF EXISTS {table}")

        else:
            where_clause = " AND ".join(f"{k} = ?" for k in where.keys())
            where_values = tuple(where.values())

            self.cursor.execute(f"""
                                    DELETE FROM {table}
                                    WHERE {where_clause};
                                """, where_values)
        
        self.conn.commit()
        print("Deleted")
            


if __name__ == '__main__':
    db = dataPlayer('ironwood.db')
    
    command1 = """CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        image TEXT NOT NULL,
        description TEXT NOT NULL,
            )"""

    db.create_table(command1)
    results = db.select("products")
    print(results)

    db.cursor.close()
    db.conn.close()

