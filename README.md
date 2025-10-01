# Address Geocoder

A simple Python script to convert addresses in Excel files to latitude and longitude coordinates using OpenStreetMap's Nominatim geocoding service.

## Description

This script reads an Excel file containing addresses and automatically geocodes them to add latitude and longitude coordinates. It's particularly useful for datasets with incomplete geographic information.

**Features:**
- Automatically detects address columns in your Excel file
- Creates LATITUDE and LONGITUDE columns if they don't exist
- Skips already geocoded addresses
- Respects API rate limits (1 request/second)
- Provides progress updates during processing
- Works with French addresses (easily adaptable for other countries)

## Requirements

- Python 3.6+
- pandas
- openpyxl
- geopy

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/address-geocoder.git
cd address-geocoder
```

2. Install required packages:
```bash
pip install pandas openpyxl geopy
```

## Usage

1. Place your Excel file in the same directory as the script (or provide the full path)

2. Edit the script to set your input and output file names:
```python
input_file = "your_file.xlsx"
output_file = "output_with_coordinates.xlsx"
```

3. Run the script:
```bash
python geocoder.py
```

## Input File Format

Your Excel file should contain at least one column with addresses. Common column names are automatically detected:
- Address columns: "Adresse", "Address", "Adresse corrigée", etc.
- Latitude columns: "LATITUDE", "Lat", etc.
- Longitude columns: "LONGITUDE", "Long", "Lng", etc.

Example:
```
| Numéro d'enregistrement | Adresse corrigée                      | LATITUDE | LONGITUDE |
|-------------------------|---------------------------------------|----------|-----------|
| 001                     | 4, rue Paul Baudasse, 34200, Sète    |          |           |
| 002                     | 98, Zone Conchylicole, 34140, Loupian|          |           |
```

## Output

The script creates a new Excel file with the same structure but with filled LATITUDE and LONGITUDE columns.

## Performance

- Processing time: ~1 second per address (API rate limit)
- For 100 addresses: ~2 minutes
- For 1000 addresses: ~17 minutes

## Limitations

- Uses free Nominatim API (respects rate limits)
- Accuracy depends on address quality and formatting
- Some addresses may not be found (will be marked as None)

## Alternative: Google Maps API

For higher accuracy and faster processing, you can modify the script to use Google Maps Geocoding API (requires API key and has associated costs).

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - feel free to use this script for any purpose.

## Acknowledgments

- Uses [Nominatim](https://nominatim.org/) geocoding service
- Built with [geopy](https://github.com/geopy/geopy) library

## Author

Abderrahmane ettounani - [Your GitHub Profile](https://github.com/ET-TOUNANI)

## Support

If you encounter any issues or have questions, please open an issue on GitHub.
