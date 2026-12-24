# 25 · Text formats and the web

HTML, XML, email and Python source itself: reading, building and sending them with
the standard library.

Read the files in this order; each one runs on its own:

| # | File | What it teaches |
|---|------|-----------------|
| 1 | [`html_parser_basics.py`](html_parser_basics.py) | Pulling links, headings and text out of HTML with `html.parser`; escaping output. |
| 2 | [`scraping_a_page.py`](scraping_a_page.py) | Fetching pages from a local test server, following links breadth-first, and obeying robots.txt. |
| 3 | [`xml_etree_basics.py`](xml_etree_basics.py) | Reading, searching, building and pretty-printing XML with ElementTree, namespaces included. |
| 4 | [`email_messages.py`](email_messages.py) | Building emails with headers, HTML alternatives and attachments, and parsing them back. |
| 5 | [`sending_email_smtplib.py`](sending_email_smtplib.py) | Sending mail with `smtplib` to a tiny fake SMTP server on your own machine. |
| 6 | [`ast_basics.py`](ast_basics.py) | Python code as a tree: `ast.parse`, visitors, `literal_eval` and transformers. |
| 7 | [`importlib_resources.py`](importlib_resources.py) | Reading data files that ship inside a package, and how to package them. |

```bash
python3 basics/25_text_formats_and_the_web/html_parser_basics.py
```

Nothing here touches the internet: the web and email lessons run their own servers on
127.0.0.1 and stop them when they finish.

## Practice

Open [`exercises/ch25_text_formats_and_the_web.py`](../../exercises/ch25_text_formats_and_the_web.py), fill in each function, and run the file until every line says `[solved]`. Stuck? Compare with [`exercises/solutions/ch25_text_formats_and_the_web.py`](../../exercises/solutions/ch25_text_formats_and_the_web.py).

## Quiz

Check what stuck: `python3 quizzes/ch25_text_formats_and_the_web.py --play` asks you the questions; run it without `--play` to see every answer explained. ([`quizzes/ch25_text_formats_and_the_web.py`](../../quizzes/ch25_text_formats_and_the_web.py))

## Try it yourself

Three small changes to make to this chapter's files, from easy to harder: [challenges for chapter 25](../../docs/challenges.md#25-text-formats-and-the-web).


## Going deeper

- [`basics/19_networking/`](../19_networking/) for sockets, HTTP servers and clients
- [`parsers/`](../../parsers/) for writing your own tokenizers and parsers
- [`parsers/json_parser.py`](../../parsers/json_parser.py) for a text format parsed by hand

---

← [24_gui_and_graphics](../24_gui_and_graphics/) · [Projects](../../projects/) →
