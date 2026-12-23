# Use elections in production

**Quick start:** from this repository's root, try any example below with `data/ee.json`. Expected output: `613801`.

## Pin a country snapshot

Use one [release](https://github.com/poliitika/elections/releases) per repository, not per country. The first release is planned as `v0.1.0`. After publication, download the `ee.json` asset during your Linux build. Pin the version and the reviewed digest from `SHA256SUMS` together in your app. Never use `main` or `latest` in a production build.

```sh
set -eu
version=v0.1.0
sha256=5736d9cb81b64d4a81f4a0b005d62e534426af231df8b584f7151ddd30051c06
url="https://github.com/poliitika/elections/releases/download/$version/ee.json"
mkdir -p data
tmp=$(mktemp data/ee.json.XXXXXX)
trap 'rm -f "$tmp"' EXIT
curl -fsSL --max-time 60 "$url" -o "$tmp"
printf '%s  %s\n' "$sha256" "$tmp" | sha256sum -c -
chmod 644 "$tmp"
mv "$tmp" data/ee.json
```

Check the terms of the pinned version before redistribution. Ship the verified file and its required license and attribution notices with the application. Read it locally from the app root:

### PHP 7.3+

```php
<?php
$data = json_decode(file_get_contents('data/ee.json'), true, 512, JSON_THROW_ON_ERROR);
echo $data['elections']['ee:election:parliament:2023']['voters'], PHP_EOL;
```

### JavaScript (Node.js, CommonJS)

```js
const data = require('./data/ee.json');
console.log(data.elections['ee:election:parliament:2023'].voters);
```

### Python 3

```python
import json
from pathlib import Path

data = json.loads(Path('data/ee.json').read_text(encoding='utf-8'))
print(data['elections']['ee:election:parliament:2023']['voters'])
```

## Upgrades

Check the [version policy](https://github.com/poliitika/.github/blob/main/docs/RELEASES.md) and changed country codes. A release changing only another country needs no update here. To upgrade, review the matching schema and `flags`, change the pin and checksum, then test and deploy. Roll back by restoring both pins.
