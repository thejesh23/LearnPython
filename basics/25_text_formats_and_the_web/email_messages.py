"""`email` — building and reading email messages.

An email is plain text with headers on top and a body below. Anything
richer (an HTML version, attachments) is a MIME "multipart" message: one
envelope holding several parts. email.message.EmailMessage builds all of
this for you; email.parser with policy.default reads it back.

This file only builds messages. Sending them is in sending_email_smtplib.py.
"""


from datetime import datetime, timezone
from email import policy
from email.message import EmailMessage
from email.parser import BytesParser
from email.utils import format_datetime, make_msgid


def simple_message() -> EmailMessage:
    message = EmailMessage()
    message["From"] = "Asha <asha@example.com>"
    message["To"] = "Ben <ben@example.com>, cara@example.com"
    message["Subject"] = "Garden club on Saturday"
    # Fixed Date and Message-ID so the output is the same every run.
    when = datetime(2025, 6, 1, 9, 30, tzinfo=timezone.utc)
    message["Date"] = format_datetime(when)
    message["Message-ID"] = "<garden-1@example.com>"
    message.set_content("Hi both,\n\nWe meet at 10am by the shed.\n\nAsha\n")
    return message


def headers_demo() -> None:
    message = simple_message()
    print(message.as_string())
    print(f"subject: {message['Subject']}")
    print(f"recipients: {message['To'].addresses}")  # parsed Address objects
    # Real code lets make_msgid() invent a unique Message-ID.
    print(f"make_msgid(domain=...) ends with: {make_msgid(domain='example.com')[-13:]}")


def alternative_message() -> EmailMessage:
    message = simple_message()
    # Add an HTML version; mail clients show the best one they can display.
    message.add_alternative(
        "<p>Hi both,</p><p>We meet at <b>10am</b> by the shed.</p>",
        subtype="html",
    )
    return message


def alternative_demo() -> None:
    message = alternative_message()
    print(f"content type: {message.get_content_type()}")
    for part in message.iter_parts():
        print(f"  part: {part.get_content_type()}")


def attachment_message() -> EmailMessage:
    message = alternative_message()
    csv_text = "plant,count\ntomato,6\nbasil,12\n"
    message.add_attachment(csv_text.encode(), maintype="text", subtype="csv",
                           filename="plants.csv")
    message.add_attachment(bytes(range(8)), maintype="application",
                           subtype="octet-stream", filename="data.bin")
    return message


def attachment_demo() -> None:
    message = attachment_message()
    print(f"content type: {message.get_content_type()}")
    for part in message.walk():
        name = part.get_filename()
        print(f"  {part.get_content_type():<26} {name or ''}")


def parse_demo() -> None:
    raw = attachment_message().as_bytes()  # what would travel over the wire
    print(f"raw message: {len(raw)} bytes")
    # policy.default gives back EmailMessage objects with the modern API.
    message = BytesParser(policy=policy.default).parsebytes(raw)
    print(f"from: {message['From']}, subject: {message['Subject']}")
    body = message.get_body(preferencelist=("plain",))
    print(f"plain body first line: {body.get_content().splitlines()[0]}")
    html = message.get_body(preferencelist=("html",))
    print(f"html body: {html.get_content().strip()[:30]}...")
    for part in message.iter_attachments():
        data = part.get_content()
        size = len(data.encode() if isinstance(data, str) else data)
        print(f"attachment {part.get_filename()}: {size} bytes")


def main() -> None:
    headers_demo()
    print()
    alternative_demo()
    print()
    attachment_demo()
    print()
    parse_demo()


if __name__ == "__main__":
    main()
