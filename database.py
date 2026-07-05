import sqlite3

def create_db():
    conn = sqlite3.connect('sales.db')
    cursor = conn.cursor()
    
    # Crear tablas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY,
            product_id INTEGER,
            quantity INTEGER,
            sale_date DATE,
            FOREIGN KEY(product_id) REFERENCES products(id)
        )
    ''')
    
    # Insertar datos de prueba
    cursor.execute("DELETE FROM sales")
    cursor.execute("DELETE FROM products")
    
    products = [
        (1, 'Laptop', 'Electronics', 1200.00),
        (2, 'Mouse', 'Electronics', 25.00),
        (3, 'Desk', 'Furniture', 150.00)
    ]
    cursor.executemany("INSERT INTO products VALUES (?, ?, ?, ?)", products)
    
    sales = [
        (1, 1, 2, '2023-10-01'),
        (2, 2, 5, '2023-10-02'),
        (3, 1, 1, '2023-10-03')
    ]
    cursor.executemany("INSERT INTO sales VALUES (?, ?, ?, ?)", sales)
    
    conn.commit()
    conn.close()
    print("Base de datos 'sales.db' creada exitosamente con datos de prueba.")

if __name__ == "__main__":
    create_db()
