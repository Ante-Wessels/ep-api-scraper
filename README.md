# EP API scraper

This script is a helper script for the mep-info-report script. 

The mep-info-report script downloads Parltrack's excellent Member of the European Parliament (MEP) data collection, writes a csv file with MEP information such as e‑mail, political group, country, membership of committees and delegations, and social media accounts. The information is also split out into committees, groups, and countries. Changes report. CiviCRM import. 

https://codeberg.org/Ante_Wessels/mep-info-report

Vrijschrift publishes the files:

https://people.vrijschrift.org/~ante/MEP-info-report/

In case Parltrack is under long term maintenance, this script can provide an alternative source for the mep-info-report script. It uses the EP API, and writes a json file. An alternative helper script is mep-scraper, which uses the EP website.

Scraping an API is easier than scraping a website. However, both may have their errors and can be unstable.


## Admin info

In a directory create a directory for this script, for instance ep-api-scraper, and another directory mep-info-report. This script writes the json to the latter directory (a good place to install mep-info-report), or writes to script directory / Files. 

The EP API allows 500 calls in 5 minutes; the script respects this limit. You may like to run the script in the evening or at night, as during the day the Parliament unfortunately may suffer from DDOS attacks.

The run script starts ep_api_scraper.py, if possible in a virtual environment venv or .venv.

The script does not take command line options; a_config.py has some options. The script provides some samples for testing; see a_data.py


## License

All data is available under the Open Database License v1.0 (ODBL) license.

https://opendatacommons.org/licenses/odbl/

The scripts are available as free software under the Affero GPL v3 license.

https://www.gnu.org/licenses/agpl-3.0.html


## History

mep-scraper is an old script. Originally it downloaded MEP pages, stored them in a dictionary, and printed out files. 

It is superseded by mep-info-report, which uses Parltrack data, stores data in a similar dictionary, and prints out. 

mep-scraper is now limited to downloading and exporting its dictionary in a json, which is used by mep-info-report.

This script provides a second alternative source. 

