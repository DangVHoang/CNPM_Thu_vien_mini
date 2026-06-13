class Reader:
    def __init__(self, reader_id, name, email, phone):
        self.reader_id = reader_id
        self.name = name
        self.email = email
        self.phone = phone

    def to_dict(self):
        return {
            "reader_id": self.reader_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone
        }

    @staticmethod
    def from_dict(data):
        return Reader(
            reader_id=data["reader_id"],
            name=data["name"],
            email=data["email"],
            phone=data["phone"]
        )

    def __str__(self):
        return f"[{self.reader_id}] {self.name} - {self.email}"