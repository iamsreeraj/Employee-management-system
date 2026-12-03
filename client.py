from datetime import date


class Client:
    def __init__(
        self, client_id, name, email, phone, program, assigned_to=None,
        status="New Lead", next_follow_up=None, notes="",
    ):
        self.client_id = int(client_id)
        self.name = name.strip()
        self.email = email.strip()
        self.phone = phone.strip()
        self.program = program
        self.assigned_to = assigned_to
        self.status = status
        self.next_follow_up = next_follow_up or date.today()
        self.notes = notes.strip()

    def as_dict(self, staff_names=None):
        staff_names = staff_names or {}
        return {
            "Client ID": self.client_id,
            "Name": self.name,
            "Email": self.email,
            "Phone": self.phone,
            "Program": self.program,
            "Assigned To": staff_names.get(self.assigned_to, "Unassigned"),
            "Status": self.status,
            "Next Follow-up": self.next_follow_up,
            "Notes": self.notes,
        }


class ClientManager:
    def __init__(self):
        self.clients = []
        self.next_client_id = 1001

    def add_client(self, name, email, phone, program, assigned_to, status, follow_up, notes):
        if not name.strip():
            raise ValueError("Client name is required.")
        if not email.strip() and not phone.strip():
            raise ValueError("Add an email address or phone number so the client can be contacted.")
        client = Client(self.next_client_id, name, email, phone, program,
                        assigned_to, status, follow_up, notes)
        self.next_client_id += 1
        self.clients.append(client)
        return client

    def get_client(self, client_id):
        return next((client for client in self.clients if client.client_id == int(client_id)), None)

    def update_client(self, client_id, **fields):
        client = self.get_client(client_id)
        if not client:
            raise ValueError("Client not found.")
        if "name" in fields and not fields["name"].strip():
            raise ValueError("Client name is required.")
        if not fields.get("email", client.email).strip() and not fields.get("phone", client.phone).strip():
            raise ValueError("Keep at least one contact method: email or phone.")
        for field, value in fields.items():
            if hasattr(client, field):
                setattr(client, field, value.strip() if isinstance(value, str) else value)
        return client
