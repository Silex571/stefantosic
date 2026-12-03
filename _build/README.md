# Demo site builder

- `shops.json`: one entry per shop (name, city, address, phone, rating, reviews, booking link, hours, barbers, services, short real Google review quotes).
- `gen.py`: `python3 gen.py <repo-root>` renders every entry in shops.json to `<repo-root>/<slug>/index.html`.

Every page carries the "Website preview concept made by Stefan Tosic... Not the official site." banner and `noindex`.
Only public facts from the shop's own Google, Booksy or Square pages. No copied photos or logos.
