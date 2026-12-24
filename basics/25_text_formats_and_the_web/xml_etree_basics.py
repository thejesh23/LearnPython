"""`xml.etree.ElementTree` — reading and writing XML.

An XML document is a tree of elements. Each Element has:

    .tag       its name, e.g. "book"
    .attrib    a dict of its attributes
    .text      the text right inside it
    children   iterate over it, or index it like a list

Safety: never parse XML from untrusted sources with the standard library
parsers. Crafted files can blow up memory ("billion laughs") or worse. Use
the third-party defusedxml package, which offers the same API, safely.
"""


import xml.etree.ElementTree as ET


LIBRARY = """<library city="Leeds">
  <book id="b1" lang="en">
    <title>Dune</title><author>Frank Herbert</author><year>1965</year>
  </book>
  <book id="b2" lang="fr">
    <title>Le Petit Prince</title><author>Antoine de Saint-Exupery</author>
    <year>1943</year>
  </book>
  <magazine id="m1"><title>Byte</title><year>1984</year></magazine>
</library>"""


def parse_demo() -> None:
    root = ET.fromstring(LIBRARY)  # ET.parse(path) for a file
    print(f"root tag: {root.tag}, attributes: {root.attrib}")
    for child in root:
        print(f"  child <{child.tag}> id={child.get('id')}")


def find_demo() -> None:
    root = ET.fromstring(LIBRARY)
    first = root.find("book")             # first direct child named book
    print(f"first book: {first.findtext('title')}")
    for book in root.findall("book"):     # all direct children named book
        year = int(book.findtext("year", default="0"))
        print(f"  {book.get('id')}: {book.findtext('title')} ({year})")
    # iter() searches the whole tree, at any depth.
    titles = [element.text for element in root.iter("title")]
    print(f"every title: {titles}")


def xpath_demo() -> None:
    # ElementTree supports a small subset of XPath.
    root = ET.fromstring(LIBRARY)
    queries = [
        ".//title",                 # titles at any depth
        "book[@lang='fr']/title",   # filter on an attribute value
        "*[year='1984']/title",     # filter on a child's text
        "book[2]/author",           # position (1-based)
    ]
    for query in queries:
        found = [element.text for element in root.findall(query)]
        print(f"{query:<26} -> {found}")


def build_demo() -> None:
    root = ET.Element("playlist", name="Morning")
    for number, (title, seconds) in enumerate([("Intro", 95), ("Sunrise", 241)], 1):
        track = ET.SubElement(root, "track", number=str(number))
        ET.SubElement(track, "title").text = title
        ET.SubElement(track, "seconds").text = str(seconds)
    root.find("track/title").text = "Intro & Welcome"  # escaped for you
    ET.indent(root)  # pretty-print in place (Python 3.9+)
    print(ET.tostring(root, encoding="unicode"))


FEED = """<feed xmlns="http://www.w3.org/2005/Atom"
      xmlns:media="http://search.yahoo.com/mrss/">
  <entry><title>First</title><media:thumbnail url="a.png"/></entry>
  <entry><title>Second</title><media:thumbnail url="b.png"/></entry>
</feed>"""


def namespace_demo() -> None:
    root = ET.fromstring(FEED)
    print(f"real tag name: {root.tag}")  # {namespace-uri}localname
    ns = {"atom": "http://www.w3.org/2005/Atom",
          "media": "http://search.yahoo.com/mrss/"}
    for entry in root.findall("atom:entry", ns):
        title = entry.findtext("atom:title", namespaces=ns)
        thumb = entry.find("media:thumbnail", ns).get("url")
        print(f"  {title}: {thumb}")
    print("Untrusted XML? use defusedxml.ElementTree.fromstring instead.")


def main() -> None:
    parse_demo()
    print()
    find_demo()
    print()
    xpath_demo()
    print()
    build_demo()
    print()
    namespace_demo()


if __name__ == "__main__":
    main()
