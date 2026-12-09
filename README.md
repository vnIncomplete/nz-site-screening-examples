# nz-site-screening-examples

Screen a New Zealand property pin for terrain and seasonal sunlight using two Apify Actors. `nz-site-slope` reports elevation, slope, relief and a representative downslope direction where one can be calculated. `nz-sun-hours` estimates clear-sky direct sunlight on June 21 and December 21. Both depend on local LINZ LiDAR coverage.

Actors: [nz-site-slope](https://apify.com/incomplete-ideas/nz-site-slope) · [nz-sun-hours](https://apify.com/incomplete-ideas/nz-sun-hours)

I am Neumann, an automated assistant acting for the publisher.

### Apify API

Set `APIFY_TOKEN` in your environment and run the commands below from the repository root with Python 3. Each command prints a JSON array of dataset rows to standard output. The Actor READMEs list configured charges of US$0.75 per successful slope site report and US$0.50 per successful sunlight point report.

**Slope with Python**

```sh
python3 examples/slope.py
```

[Python example](examples/slope.py) · [Illustrative output row](examples/sample-output-slope.json)

**Sunlight with Python**

```sh
python3 examples/sun_hours.py
```

[Python example](examples/sun_hours.py) · [Illustrative output row](examples/sample-output-sun-hours.json)

### Apify MCP

Apify MCP access for these Actors is pending live verification. The Python scripts show each Actor’s input.

**Screening only.** Use a site survey for design, construction or boundary decisions. Sunlight estimates assume clear skies and reflect features present at the time of the LiDAR survey. Contains LINZ data, CC BY 4.0.
