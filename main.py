from gmail_service import get_unread_emails
from ai_summary import summarize_email

emails = get_unread_emails(max_results=3)

for email in emails:
    print("=" * 80)
    print("De:", email["from"])
    print("Asunto:", email["subject"])
    print()

    resumen = summarize_email(
        email["subject"],
        email["body"]
    )

    print(resumen)