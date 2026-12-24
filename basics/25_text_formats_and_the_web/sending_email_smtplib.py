"""`smtplib` — sending email, tested against a fake server on your machine.

SMTP is a simple line-based conversation:

    client: EHLO me          server: 250 hello
    client: MAIL FROM:<a@x>  server: 250 OK
    client: RCPT TO:<b@y>    server: 250 OK
    client: DATA             server: 354 send it, end with "."
    client: ...message...    server: 250 queued
    client: QUIT             server: 221 bye

The old smtpd test server was removed in Python 3.12, so this lesson writes
a tiny one with socketserver on 127.0.0.1. Nothing leaves your computer.
"""


import smtplib
import socketserver
import threading
from collections.abc import Iterator
from contextlib import contextmanager


class FakeSMTPHandler(socketserver.StreamRequestHandler):
    """Speak just enough SMTP for smtplib, and record what arrives."""

    def reply(self, line: str) -> None:
        self.wfile.write(line.encode() + b"\r\n")

    def handle(self) -> None:
        mail: dict[str, object] = {"from": "", "to": [], "data": ""}
        self.reply("220 fake.local ESMTP ready")
        while line := self.rfile.readline():
            command = line.decode().rstrip("\r\n")
            verb = command[:4].upper()
            if verb in {"EHLO", "HELO"}:
                self.reply("250 fake.local hello")
            elif verb == "MAIL":
                mail["from"] = command.split(":", 1)[1].strip()
                self.reply("250 OK")
            elif verb == "RCPT":
                mail["to"].append(command.split(":", 1)[1].strip())
                self.reply("250 OK")
            elif verb == "DATA":
                self.reply("354 end data with <CR><LF>.<CR><LF>")
                lines = []
                while (data := self.rfile.readline()) not in (b".\r\n", b""):
                    lines.append(data.decode())
                mail["data"] = "".join(lines)
                self.server.received.append(dict(mail))
                self.reply("250 OK queued")
            elif verb == "QUIT":
                self.reply("221 bye")
                return
            else:
                self.reply("502 command not implemented")


class FakeSMTPServer(socketserver.ThreadingTCPServer):
    daemon_threads = True

    def __init__(self) -> None:
        super().__init__(("127.0.0.1", 0), FakeSMTPHandler)  # 0 = any free port
        self.received: list[dict[str, object]] = []


@contextmanager
def fake_smtp() -> Iterator[FakeSMTPServer]:
    server = FakeSMTPServer()
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield server
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


def server_demo() -> None:
    with fake_smtp() as server:
        print(f"fake SMTP server listening on {server.server_address[0]}")
    print("fake server stopped")


def raw_demo() -> None:
    # sendmail() takes addresses and an already-formatted message string.
    with fake_smtp() as server:
        host, port = server.server_address
        with smtplib.SMTP(host, port, timeout=5) as client:
            code, banner = client.ehlo()
            print(f"EHLO -> {code} {banner.decode()}")
            client.sendmail("asha@example.com", ["ben@example.com"],
                            "Subject: hi\r\n\r\nJust testing.\r\n")
        mail = server.received[0]
        print(f"server got MAIL FROM {mail['from']} RCPT TO {mail['to']}")
        print(f"server got data: {mail['data']!r}")


def main() -> None:
    server_demo()
    print()
    raw_demo()


if __name__ == "__main__":
    main()
