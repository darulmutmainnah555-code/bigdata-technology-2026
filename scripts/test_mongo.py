from pymongo import MongoClient

uri = "mongodb+srv://230104040206_db_syfa_bigdata:admin123@cluster0.5ue95lb.mongodb.net/?appName=Cluster0"

try:
    client = MongoClient(uri)
    print("Koneksi berhasil!")
    print(client.list_database_names())
except Exception as e:
    print("Koneksi gagal:", e)
