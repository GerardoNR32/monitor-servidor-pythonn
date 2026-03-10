import psutil
import sqlite3
import time
import datetime

# Conectar a la base de datos (la crea automáticamente)
conn = sqlite3.connect("servidor.db")
cursor = conn.cursor()

# Crear tabla si no existe
cursor.execute('''
    CREATE TABLE IF NOT EXISTS metricas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT,
        cpu REAL,
        ram REAL,
        disco REAL
    )
''')
conn.commit()

print(" Monitor de Servidor iniciado...")
print("Presiona Ctrl+C para detener\n")

try:
    while True:
        cpu   = psutil.cpu_percent(interval=1)
        ram   = psutil.virtual_memory().percent
        disco = psutil.disk_usage('/').percent
        fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute(
            "INSERT INTO metricas (fecha, cpu, ram, disco) VALUES (?, ?, ?, ?)",
            (fecha, cpu, ram, disco)
        )
        conn.commit()

        print(f"[{fecha}]  CPU: {cpu}%  |  RAM: {ram}%  |  Disco: {disco}%")

        if cpu > 80:
            print("⚠️  ALERTA: CPU alto!")
        if ram > 85:
            print("⚠️  ALERTA: RAM alta!")

        time.sleep(5)

except KeyboardInterrupt:
    print("\nMonitor detenido.")
    conn.close()