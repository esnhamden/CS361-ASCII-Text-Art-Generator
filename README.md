# CS361 ASCII Text Art Generator

Generate ASCII text art.

## Prerequisites

Flask and pyfiglet are required.

```shell
pip install -r requirements.txt
```

## Using the service

### Get a list of available fonts

To get a list of available fonts, make a GET request to the `/api/ascii/fonts` endpoint.

#### Example

Request:

```http
GET /api/ascii/fonts HTTP/1.1
```

Response headers:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

Response body:

```text
[
"alphabet",
"bigchief",
"stick_letters",
"octal",
"tengwar",
"krak_out",
"bulbhead",
"js_bracket_letters",
"fbr1____",
"broadway_kb",
"nvscript",
"lean",
"straight",
"z-pilot_",
"ripper!_",
"rowancap",
"stampatello",
"future_2",
"fourtops",
"ivrit",
"flower_power",
"filter",
]
```

Note: Only a small selection of available fonts is shown in this example.

### Get info for a font

To get info for a font, make a GET request to the `/api/ascii/fonts/{font_name}` endpoint.

#### Example

Request:

```http
GET /api/ascii/fonts/doom HTTP/1.1
```

Response headers:

```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
```

Response body:

```text
DOOM by Frans P. de Vries <fpv@xymph.iaf.nl>  18 Jun 1996
based on Big by Glenn Chappell 4/93 -- based on Standard
figlet release 2.1 -- 12 Aug 1994
Permission is hereby given to modify this font, as long as the
modifier's name is placed on a comment line.

Explanation of first line:
a    - should always be `a', for now
$    - the "hardblank" -- prints as a blank, but can't be smushed
8    - height of a character
6    - height of a character, not including descenders
14   - max line length (excluding comment lines) + a fudge factor
15   - default smushmode for this font
16   - number of comment lines
```

### Generate ASCII text art from a font

To generate ASCII text art from your text, make a POST request to the `/api/ascii` endpoint. Include the text and font in the request body.

#### Example

Request:

```http
POST /api/ascii HTTP/1.1
Content-Type: application/json

{
    "text": "Hello world!",
    "font": "doom"
}
```

Response headers:

```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
```

Response body:

```text
 _   _      _ _                            _     _ _
| | | |    | | |                          | |   | | |
| |_| | ___| | | ___   __      _____  _ __| | __| | |
|  _  |/ _ \ | |/ _ \  \ \ /\ / / _ \| '__| |/ _` | |
| | | |  __/ | | (_) |  \ V  V / (_) | |  | | (_| |_|
\_| |_/\___|_|_|\___/    \_/\_/ \___/|_|  |_|\__,_(_)
```

### Generate ASCII text art with a random font

To generate ASCII text art with a random font from your text, make a POST request to the `/api/ascii/random` endpoint. Include the text in the request body.

#### Example

Request:

```http
POST /api/ascii/random HTTP/1.1
Content-Type: application/json

{
    "text": "Hello world!",
}
```

Response headers:

```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
```

Response body:

```text
                                          __
 _____     _ _                      _   _|  |
|  |  |___| | |___    _ _ _ ___ ___| |_| |  |
|     | -_| | | . |  | | | | . |  _| | . |__|
|__|__|___|_|_|___|  |_____|___|_| |_|___|__|
```
