# silly-api

The primary asset of this repository is a collection of JSON files containing arrays of strings:

 - dracula flow
 - deep space nine quotes
 - star trek quotes

Additionally, in `src/`, you can find ready-to-run Python scripts for serving these random strings via REST API.

It's not particularly good code, but it's a starting point. You can modify the port and file paths to whatever you want before running the scripts. They are all the same, except for file path and port.

These are in action at `api.queenkjuul.xyz`:
 
 - [https://api.queenkjuul.xyz/dracula](https://api.queenkjuul.xyz/dracula)
 - [https://api.queenkjuul.xyz/trek](https://api.queenkjuul.xyz/trek)
 - [https://api.queenkjuul.xyz/ds9](https://api.queenkjuul.xyz/ds9)

## usage

requires python3

```sh
git clone https://github.com/queenkjuul/silly-api.git
cd silly-api
python src/trek.py # or dracula.py, ds9.py
# prints "Server started $HOST:$PORT"
# go to the printed address in your browser, or
# in another shell, run 
curl http://$HOST:$PORT # this is probably http://localhost:8004 or similar
```

## other silly APIs

 - [chicagoland suburb names](https://api.queenkjuul.xyz/chicagoland) ([source](https://github.com/queenkjuul/chicagoland-generator))
 - [pictures of phillip](https://api.queenkjuul.xyz/phillip)
 - [ferengi rules of acquisition (`/ferengi/[:id]`)](https://api.queenkjuul.xyz/ferengi) ([source](https://github.com/queenkjuul/rules-of-acquisition))