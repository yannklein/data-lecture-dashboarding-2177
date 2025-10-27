default: setup load_data

setup:
	pip install dash
	pip install dash-bootstrap-components

load_data:
	curl https://raw.githubusercontent.com/owid/co2-data/refs/heads/master/owid-co2-data.csv > emissions.csv
	cp emissions.csv nextlevel
