# Description

Script to extract melting data from 'Multicomponent Data' in Applied Biosystems 7500 exported spreadsheet.

To use this script, export your AB 7500 experiment to .xls, checking the "Multicomponent Data" box. Place the .xls file in the script's folder and run it as described in the "Usage" section. The script will ask you for a few clarifying details regarding the output file type. That's all.

It requires Numpy and Pandas dependencies. A bit much for such a simple script. But you likely already have an environment with these dependencies, so it's not a big deal.

# Install

Do the following commands in your venv:

```
git clone https://github.com/neon-softhamster/AB-data-extractor.git
cd AB-data-extractor
pip install -r requirements.txt
```

In order to run:

```
python AB-data-extractor.py
```

# Usage

Script will ask you which file you want to process and which column names (and etc.) you desire.
To add column masks and other masks simply write it in AB-data-extractor.py in "Add templates here" section.

