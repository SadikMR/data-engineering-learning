# ----------------------------
# Problem: Violates SRP
# ----------------------------

class Report:
    def generate(self):
        return "Monthly Sales Report"

    def save_to_file(self, report):
        print(f"Saving '{report}' to file")

    def send_email(self, report):
        print(f"Sending '{report}' via email")


print("=== Problem ===")
report = Report()
content = report.generate()
report.save_to_file(content)
report.send_email(content)


# ----------------------------
# Solution: Follows SRP
# ----------------------------

class ReportGenerator:
    def generate(self):
        return "Monthly Sales Report"


class ReportSaver:
    def save_to_file(self, report):
        print(f"Saving '{report}' to file")


class EmailSender:
    def send_email(self, report):
        print(f"Sending '{report}' via email")


print("\n=== Solution ===")

generator = ReportGenerator()
saver = ReportSaver()
email_sender = EmailSender()

content = generator.generate()
saver.save_to_file(content)
email_sender.send_email(content)