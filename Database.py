import sqlite3

class Database:

    def __init__(self):
        self.connection = sqlite3.connect('contacts.db')

    def get_contact_from_phone(self, phone):
        cursor = self.connection.cursor()
        cursor.execute('SELECT first_name, last_name, age FROM Contacts WHERE phone = ?', (phone,))
        results = cursor.fetchall()
        return results

    def add_contact(self, phone, f_name, l_name, age = "NULL"):
        if self.get_contact_from_phone(phone) == []:
            cursor = self.connection.cursor()
            cursor.execute('INSERT INTO Contacts (first_name, last_name, age, phone) VALUES (?, ?, ?, ?)', (f_name, l_name, age, phone,))
            self.connection.commit()
        else: return True

    def edit_contact(self, phone, f_name, l_name, age = "NULL"):
        cursor = self.connection.cursor()
        cursor.execute('UPDATE Contacts SET (first_name, last_name, age) = (?, ?, ?) WHERE phone = ?', (f_name, l_name, age, phone,))
        self.connection.commit()

if __name__ == "__main__":

    data = Database()
    result = data.get_contact_from_phone("057772849")
    data.edit_contact('053000001', 'f', 'k', 11)
    print(result)

