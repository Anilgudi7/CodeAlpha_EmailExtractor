import re

# Read the sample text file
with open("sample.txt", "r") as file:
    text = file.read()

# Find email addresses using Regular Expressions
emails = re.findall(
    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
    text
)

# Save extracted email addresses
with open("extracted_emails.txt", "w") as file:
    for email in emails:
        file.write(email + "\n")

# Display the extracted emails
print("Extracted Email Addresses:")

for email in emails:
    print(email)

print("\nEmail addresses saved successfully!")