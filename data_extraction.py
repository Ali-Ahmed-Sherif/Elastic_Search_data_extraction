import pyodbc
from dotenv import load_dotenv
load_dotenv()
import os
# Define connection parameters
server = r'host.docker.internal\SQLEXPRESS'  # or localhost / IP address
database = 'AdventureWorksDW2022'
username = 'elastic'  # set SQL Server username for SQL Authentication
password = '1234' # QL Server password for SQL Authentication
# If you want Windows Authentication on a Windows host, leave username/password blank
# and use Trusted_Connection=yes. This will not work from a Linux-based Docker container.
driver = '{ODBC Driver 18 for SQL Server}'  # Use Driver 17 if using older drivers

# Create connection string
conn_parts = [
    f'DRIVER={driver}',
    r'SERVER=host.docker.internal\SQLEXPRESS,1433',
    f'DATABASE={database}',
]
print(conn_parts)

if username and password:
    conn_parts.extend([f'UID={username}', f'PWD={password}'])
else:
    conn_parts.append('Trusted_Connection=yes')

conn_str = ';'.join(conn_parts) + ';' + 'TrustServerCertificate=yes'+';'+'Encrypt=optional'+';'
print(conn_str)
try:
    # Connect to database
    conn = pyodbc.connect(conn_str)
    cursor = conn.cursor()
    print("Successfully connected to SQL Server!")

    # Example Query
    cursor.execute("select Top 5 * from dbo.DimDate;")
    rows = cursor.fetchall()

    for row in rows:
        print(row)

except Exception as e:
    print(f"Error connecting to database: {e}")

finally:
    # Always close the connection
    if 'conn' in locals() and conn:
        conn.close()