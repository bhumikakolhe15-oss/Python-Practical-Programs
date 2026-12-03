# Unit 3 - Q2: String slicing, indexing and formatting

full_name = input("Enter full name (first and last name): ").strip()
email = input("Enter email address: ").strip()
mobile = input("Enter mobile number: ").strip()

parts = full_name.split()
first_name = parts[0] if parts else ""
last_name = parts[-1] if len(parts) > 1 else ""

email_parts = email.split("@")
username = email_parts[0] if len(email_parts) == 2 else "Invalid email"
domain = email_parts[1] if len(email_parts) == 2 else "Invalid email"

print("\n----- STUDENT INFORMATION -----")
print(f"Full Name: {full_name}")
print(f"First Name: {first_name}")
print(f"Last Name: {last_name}")
print(f"Reversed Name: {full_name[::-1]}")
print(f"Email Username: {username}")
print(f"Email Domain: {domain}")
print(f"Last four mobile digits: {mobile[-4:]}")
print("Positive indexing (first character):", full_name[0] if full_name else "")
print("Negative indexing (last character):", full_name[-1] if full_name else "")
print("format() example: Name: {}".format(full_name))
print("Percent formatting example: Mobile: %s" % mobile)
