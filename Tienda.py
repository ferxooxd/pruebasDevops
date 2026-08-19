class Store:
    def __init__(self, id, name, address, city, phone, active=True):
        self.id = id
        self.name = name
        self.address = address
        self.city = city
        self.phone = phone
        self.active = active

    def __str__(self):
        return f"Store(id={self.id}, name='{self.name}', city='{self.city}')"

    store = Store(
    1,
    "Tienda Central",
    "Carrera 10 # 20-30",
    "Bogotá",
    "3001234567"
)

print(store)