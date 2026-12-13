"""A multi-client chat server over TCP sockets, one thread per client.

Every chat app is, underneath, a server that keeps a list of connected
clients and passes lines of text between them. The protocol here is plain
text, one message per line, so you could even talk to it with `nc`:

    stage 1  a server that accepts clients, asks for a nickname, broadcasts
    stage 2  commands: /list, /msg NICK TEXT, /quit
    stage 3  a scripted demo: three clients chat, then a clean shutdown

The demo listens on 127.0.0.1 on a port the operating system picks and stops
when it is done. To run a real server and join it from two terminals:

    python3 projects/chat_server.py --serve 5555
    nc 127.0.0.1 5555            (in another terminal, once per user)

Uses:
    07_collections         a dict of nickname -> connection
    09_classes             a ChatServer class that owns its threads
    11_errors              OSError when a client vanishes
    12_modules_io          socket.makefile turns a socket into a text file
    16_threads_and_processes  threads, a Lock, an Event for shutdown
    19_networking          TCP sockets, servers and clients
"""


import socket
import sys
import threading
from collections.abc import Callable
from typing import Any


class ChatServer:
    """Accept clients; each gets a thread that reads its lines."""

    def __init__(self, port: int = 0) -> None:
        self.listener = socket.create_server(("127.0.0.1", port))
        self.listener.settimeout(0.1)  # so the accept loop can notice stop
        self.port = self.listener.getsockname()[1]
        self.clients: dict[str, socket.socket] = {}
        self.lock = threading.Lock()
        self.stopping = threading.Event()
        self.threads: list[threading.Thread] = []

    def start(self) -> "ChatServer":
        self._spawn(self._accept_loop)
        return self

    def _spawn(self, target: Callable[..., None], *args: Any) -> None:
        thread = threading.Thread(target=target, args=args, daemon=True)
        self.threads.append(thread)
        thread.start()

    def _accept_loop(self) -> None:
        while not self.stopping.is_set():
            try:
                conn, _addr = self.listener.accept()
            except TimeoutError:
                continue
            except OSError:
                break
            conn.settimeout(None)
            self._spawn(self._serve_client, conn)

    def send(self, conn: socket.socket, line: str) -> None:
        try:
            conn.sendall((line + "\n").encode())
        except OSError:
            pass  # the client is gone; its own thread will clean up

    def broadcast(self, line: str, skip: str = "") -> None:
        with self.lock:
            targets = [c for nick, c in self.clients.items() if nick != skip]
        for conn in targets:
            self.send(conn, line)

    def _serve_client(self, conn: socket.socket) -> None:
        reader = conn.makefile("r", encoding="utf-8")
        nick = ""
        try:
            self.send(conn, "* welcome! what is your nickname?")
            nick = reader.readline().strip()
            with self.lock:
                taken = not nick or nick in self.clients
                if not taken:
                    self.clients[nick] = conn
            if taken:
                self.send(conn, "* that nickname is taken, bye")
                nick = ""
                return
            self.send(conn, f"* hello {nick}")
            self.broadcast(f"* {nick} joined", skip=nick)
            for line in reader:
                if not self.handle(nick, conn, line.strip()):
                    break
        except OSError:
            pass
        finally:
            if nick:
                with self.lock:
                    self.clients.pop(nick, None)
                self.broadcast(f"* {nick} left")
            reader.close()
            conn.close()

    def handle(self, nick: str, conn: socket.socket, line: str) -> bool:
        """Deal with one line; return False to hang up."""
        if line:
            self.broadcast(f"<{nick}> {line}", skip=nick)
        return True

    def stop(self) -> None:
        self.stopping.set()
        self.listener.close()
        with self.lock:
            conns = list(self.clients.values())
        for conn in conns:
            try:
                conn.shutdown(socket.SHUT_RDWR)  # wakes the reading thread
            except OSError:
                pass
        for thread in self.threads:
            thread.join(timeout=2)


class Client:
    """A scripted chat user: send lines, read what the server sent back."""

    def __init__(self, port: int, nick: str) -> None:
        self.nick = nick
        self.sock = socket.create_connection(("127.0.0.1", port), timeout=5)
        self.reader = self.sock.makefile("r", encoding="utf-8")
        self.inbox: list[str] = []
        self.expect(1)  # the welcome line
        self.say(nick)
        self.expect(1)  # "hello <nick>"

    def say(self, line: str) -> None:
        self.sock.sendall((line + "\n").encode())

    def expect(self, count: int) -> list[str]:
        """Read exactly `count` lines, so the demo stays in step."""
        got = [self.reader.readline().rstrip("\n") for _ in range(count)]
        self.inbox += got
        return got

    def close(self) -> None:
        self.reader.close()
        self.sock.close()


def serve(port: int) -> None:
    server = ChatServer(port).start()
    print(f"chat server on 127.0.0.1:{server.port}, Ctrl+C to stop")
    try:
        server.stopping.wait()
    except KeyboardInterrupt:
        print()
    finally:
        server.stop()


def broadcast_demo() -> None:
    print("== stage 1: nicknames and broadcast ==")
    server = ChatServer().start()
    ann = Client(server.port, "ann")
    ben = Client(server.port, "ben")
    print(f"ann sees: {ann.expect(1)}")
    ben.say("hi everyone")
    print(f"ann sees: {ann.expect(1)}")
    ben.close()
    print(f"ann sees: {ann.expect(1)}")
    ann.close()
    server.stop()
    print("server stopped")


class CommandChatServer(ChatServer):
    """The same server, plus slash commands."""

    def handle(self, nick: str, conn: socket.socket, line: str) -> bool:
        command, _, rest = line.partition(" ")
        match command:
            case "/quit":
                self.send(conn, "* bye")
                return False
            case "/list":
                with self.lock:
                    names = sorted(self.clients)
                self.send(conn, "* online: " + ", ".join(names))
            case "/msg":
                target, _, text = rest.partition(" ")
                with self.lock:
                    other = self.clients.get(target)
                if other is None or not text:
                    self.send(conn, "* usage: /msg NICK TEXT (to someone online)")
                else:
                    self.send(other, f"[{nick} -> you] {text}")
                    self.send(conn, f"* sent to {target}")
            case _ if command.startswith("/"):
                self.send(conn, f"* unknown command {command}")
            case _:
                return super().handle(nick, conn, line)
        return True


def commands_demo() -> None:
    print("== stage 2: slash commands ==")
    server = CommandChatServer().start()
    ann = Client(server.port, "ann")
    ben = Client(server.port, "ben")
    ann.expect(1)  # "ben joined"
    ann.say("/list")
    print(f"ann /list      -> {ann.expect(1)}")
    ann.say("/msg ben psst")
    print(f"ann /msg ben   -> {ann.expect(1)}, ben gets {ben.expect(1)}")
    ann.say("/msg zed hi")
    print(f"ann /msg zed   -> {ann.expect(1)}")
    ben.say("/dance")
    print(f"ben /dance     -> {ben.expect(1)}")
    ben.say("/quit")
    print(f"ben /quit      -> {ben.expect(1)}, ann gets {ann.expect(1)}")
    for client in (ann, ben):
        client.close()
    server.stop()


SCRIPT = [
    ("ann", "hello, anyone here?"),
    ("ben", "hi ann!"),
    ("cat", "/list"),
    ("cat", "morning both"),
    ("ann", "/msg cat want to pair on the scraper later?"),
    ("cat", "/msg ann yes, after lunch"),
    ("ben", "/quit"),
    ("ann", "see you"),
]


def transcript_demo() -> None:
    print("== stage 3: a scripted chat ==")
    server = CommandChatServer().start()
    users: dict[str, Client] = {}
    for nick in ["ann", "ben", "cat"]:
        users[nick] = Client(server.port, nick)
        for other in list(users)[:-1]:
            users[other].expect(1)  # "<nick> joined"
    for client in users.values():
        client.inbox.clear()
    online = list(users)
    for nick, line in SCRIPT:
        users[nick].say(line)
        if line.startswith(("/list", "/msg")):
            users[nick].expect(1)  # the server's answer to the sender
            if line.startswith("/msg"):
                users[line.split()[1]].expect(1)  # the private message
        elif line == "/quit":
            users[nick].expect(1)  # "bye"
            online.remove(nick)
            for other in online:
                users[other].expect(1)  # "<nick> left"
        else:
            for other in online:
                if other != nick:
                    users[other].expect(1)
    for nick, client in users.items():
        print(f"-- what {nick} saw --")
        for line in client.inbox:
            print(f"   {line}")
        client.close()
    server.stop()
    print(f"server stopped, clients left: {len(server.clients)}")


def main() -> None:
    if "--serve" in sys.argv:
        serve(int(sys.argv[sys.argv.index("--serve") + 1]))
        return
    broadcast_demo()
    print()
    commands_demo()
    print()
    transcript_demo()


if __name__ == "__main__":
    main()
