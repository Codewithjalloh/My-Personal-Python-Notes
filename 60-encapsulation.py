"""
Encapsulation — Grouping data and the methods that operate on it inside a class, exposing a clear
public interface while keeping internal details manageable.
"""

# Encapsulation — bundle data and behavior in one class
class Email:
    def __init__(self, sender, recipient, subject, body):
        # Store email fields as instance attributes
        self.sender = sender
        self.recipient = recipient
        self.subject = subject
        self.body = body

    def send_email(self):
        # Placeholder for send logic
        pass

    def read_email(self):
        # Placeholder for read logic
        pass
