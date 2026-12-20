# ecommerce-data-platform

Requests exchange rates (from USD to EUR, GBP and MXN) from the Frankfurter API and loads them into a PostgreSQL database.

## Requirements

- Python 3 (developed and tested with 3.14)
- Libraries listed in `requirements.txt`
- PostgreSQL

## Setup

1. Clone the repository:

   ```powershell
   git clone https://github.com/JCdataengineer/ecommerce-data-platform.git
   ```

2. Enter the folder:

   ```powershell
   cd ecommerce-data-platform
   ```

3. Create a virtual environment:

   ```powershell
   python -m venv .venv
   ```

4. Activate the virtual environment (Windows, PowerShell):

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

5. Install the dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

6. Create the database. In pgAdmin, open the Query Tool on your PostgreSQL server and run:

   ```sql
   CREATE DATABASE ecommerce_data_platform;
   ```

7. Create the table. Open `schema.sql` in the Query Tool of the `ecommerce_data_platform` database and run it.

8. Set the database password in the same terminal where you will run the script:

   ```powershell
   $env:PGPASSWORD="your_password"
   ```

   The connection settings below are optional. If they are not defined, these defaults are used:

   | Variable | Default |
   |---|---|
   | `PGHOST` | `localhost` |
   | `PGPORT` | `5432` |
   | `PGDATABASE` | `ecommerce_data_platform` |
   | `PGUSER` | `postgres` |

## Usage

Run the script from the project folder:

```powershell
python extract_rates.py
```

The script prints the exchange rate for each currency and loads the data into the `ecommerce_data_platform` database.

To verify the result, run `SELECT * FROM exchange_rates;`. Running the script twice does not create duplicate rows.

## Example output

```
EUR : 0.90794
GBP : 0.75767
MXN : 18.5609
```

## Project status

This project is under development. At the moment, it extracts and loads the data. The plan is to use it to convert prices between currencies on an e-commerce platform.