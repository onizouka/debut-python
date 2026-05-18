from faker import Faker
from tabulate import tabulate
fake = Faker('fr_FR')

utilisateur = []
for _ in range(5):
    utilisateur.append({
        "Name": fake.last_name(),
        "Email": fake.email(),
        "Ville": fake.city(),
    })

print(tabulate(utilisateur, headers="keys", tablefmt="rounded_outline"))