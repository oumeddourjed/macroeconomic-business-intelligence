[README_txt.txt](https://github.com/user-attachments/files/36775021/README_txt.txt)
WORLD BANK WDI TRADE & MACROECONOMIC DATABASE
PROJECT README
DATA ANALYST:oumeddour djed
======================================================================

1. PROJECT PURPOSE
----------------------------------------------------------------------

This project collects, organizes, and stores World Bank World
Development Indicators (WDI) related to trade and macroeconomic
conditions. It combines two collection approaches:

  A. Manual extraction from the World Bank DataBank into Excel.
  B. Programmatic extraction through the World Bank Indicators REST API.

The data can be explored as country/indicator/year observations and
stored in a relational MySQL/MariaDB database that can be imported
through phpMyAdmin.

The assignment asks for a manual download, a working API extraction
script, organized folders, and a README documenting the selected
theme, country ISO codes, and indicator IDs.

2. THEME, SCOPE, AND DATASET FACTS
----------------------------------------------------------------------

Chosen theme:
  Trade and macroeconomic indicators, with related national accounts,
  external debt, balance of payments, prices, finance, public finance,
  labour market, population, and development indicators.

Manual Excel workbook:
  File: P_Data_Extract_From_World_Development_Indicators.xlsx
  Sheets:
    - Data
    - Series - Metadata

Verified manual workbook contents:
  - 65 distinct indicators.
  - 5 countries.
  - 20 annual periods: 2006 through 2025.
  - 325 country-indicator series (5 countries x 65 indicators).
  - 6,500 country-indicator-year combinations (325 x 20).
  - 5,815 non-missing numeric values; missing cells are stored as NULL
    in the relational database.

Countries present in the manual workbook:
  DZA - Algeria
  CHN - China
  FRA - France
  ITA - Italy
  TUN - Tunisia

The API script is configured for 10 countries:
  DZA - Algeria
  MAR - Morocco
  TUN - Tunisia
  EGY - Egypt
  TUR - Türkiye
  FRA - France
  ESP - Spain
  ITA - Italy
  DEU - Germany
  CHN - China

Important scope note:
  The supplied manual workbook covers 2006-2025 (20 years), not 30 years.
  The assignment's manual exploration task asks for the last 30 years.
  The workbook therefore does not, by itself, demonstrate full compliance
  with that 30-year requirement. If the instructor enforces it, download
  the additional earlier years from DataBank and extend the database's
  years and observations.

  The API script is configured for the required 10 countries and last
  20 years. The script file was supplied, but this documentation does
  not claim that the API was successfully run or that its JSON/CSV
  output files were supplied. Run it and verify the output before
  submission.

3. INDICATOR SELECTION: HOW AND WHY
----------------------------------------------------------------------

The indicator catalogue contains 65 WDI series. The selection is broad
rather than limited to GDP alone, so that the dataset can support
comparisons across trade, external balances, debt, public finance,
prices, finance, employment, and demographic conditions.

Examples from the selected list include:
  NE.EXP.GNFS.CD       Exports of goods and services (current US$)
  NE.IMP.GNFS.CD       Imports of goods and services (current US$)
  NE.TRD.GNFS.ZS       Trade (% of GDP)
  BM.GSR.GNFS.CD       Imports of goods and services (BoP, current US$)
  BN.CAB.XOKA.CD       Current account balance (BoP, current US$)
  BX.KLT.DINV.CD.WD    Foreign direct investment, net inflows
  DT.DOD.DECT.CD       External debt stocks
  FP.CPI.TOTL.ZG       Inflation, consumer prices (annual %)
  NY.GDP.MKTP.CD       GDP (current US$)
  NY.GDP.MKTP.KD.ZG    GDP growth (annual %)
  SL.UEM.TOTL.ZS       Unemployment, total (% of total labour force)
  SP.POP.TOTL          Population, total
  TX.VAL.MRCH.CD.WT    Merchandise exports (current US$)
  TM.VAL.MRCH.CD.WT    Merchandise imports (current US$)

Why this range was selected:
  - Trade measures show exports, imports, and trade openness.
  - Balance-of-payments and current-account indicators show external
    financial relationships.
  - GDP and sector shares provide context for economic size and structure.
  - Inflation, exchange rates, and interest rates help describe stability.
  - Debt and fiscal indicators add public-finance context.
  - Employment, poverty, and population measures add socioeconomic context.

The full indicator codes, names, definitions, sources, topics, units,
periodicity, methodology, limitations, notes, and licence URLs are stored
in the indicators table, sourced from the workbook's metadata sheet.

4. COUNTRY SELECTION: HOW AND WHY
----------------------------------------------------------------------

The manual workbook includes Algeria, China, France, Italy, and Tunisia.
These are the five countries actually present in the supplied workbook.
The group offers a varied set of economies for comparison, including
North African countries and European/Asian reference economies.

The API script expands the target group to ten countries by adding
Morocco, Egypt, Türkiye, Spain, and Germany. This creates a wider
comparison group while retaining Algeria as a central reference.

The README records the actual codes from the supplied files; it does not
claim that all ten countries are already present in the manual Excel file.

5. DATA COLLECTION WORKFLOW
----------------------------------------------------------------------

TASK 2 - MANUAL DATA EXPLORATION
--------------------------------

1. Open the World Bank DataBank / World Development Indicators portal.
2. Select the trade and macroeconomic indicator series required for the
   project. The chosen series are listed in the workbook's metadata sheet.
3. Select the target countries and annual period.
4. Export the structured result in Excel or CSV format.
5. Save the downloaded source workbook in:
       01_Manual_Downloads/
6. Keep the original downloaded workbook unchanged. Work on a copy if
   any cleaning or formatting is needed.
7. Check that the Data sheet contains country names, ISO3 codes, series
   names, indicator codes, and annual columns.
8. Check the Series - Metadata sheet to retain indicator definitions,
   source information, units, and methodology.

Why manual extraction was retained:
  It provides a traceable source workbook and a human-readable way to
  inspect indicator selection, country coverage, years, and metadata.
  It also gives a reproducible input for the SQL database.

Manual extraction limitation:
  The supplied workbook spans 2006-2025. Extend the download if the
  assignment's 30-year manual requirement is mandatory.

TASK 3 - PROGRAMMATIC EXTRACTION
--------------------------------

Script:
       03_Scripts/extract_worldbank_api.py

Language:
       Python

Dependency:
       requests

Install dependency:
       python -m pip install requests

Run from the project root:
       python 03_Scripts/extract_worldbank_api.py

The script uses the World Bank Indicators REST API:
       https://api.worldbank.org/v2/country/{countries}/indicator/{indicator}

Configured scope:
  - 65 indicator IDs.
  - 10 country ISO3 codes.
  - 2006:2025 (20 years).

What the script does:
  1. Creates 02_Programmatic_Extracts/ and its json/ subfolder.
  2. Requests each indicator for the ten configured countries.
  3. Requests API pages until all pages for that indicator are collected.
  4. Retries a failed request up to three times.
  5. Saves one raw JSON file per indicator.
  6. Builds one combined CSV containing country code/name, indicator
     code/name, year, and value.
  7. Prints the number of rows written and any failed indicator IDs.

Expected output paths:
       02_Programmatic_Extracts/json/
       02_Programmatic_Extracts/worldbank_trade_macro_10countries_2006_2025.csv

After running:
  - Confirm that JSON files were created.
  - Open the combined CSV and verify its headers and rows.
  - Check the terminal output for failed indicators.
  - Do not report a successful API extraction unless these checks pass.

6. DATABASE DESIGN AND REASONING
----------------------------------------------------------------------

Database name:
       wdi_trade_bi

Engine:
       MySQL / MariaDB using InnoDB

Character set:
       utf8mb4

The relational design uses five tables:

COUNTRIES
  Stores one row per country.
  Primary key: country_code.
  country_name is unique.

INDICATORS
  Stores one row per WDI indicator and its metadata.
  Primary key: indicator_code.
  It includes definitions, source, topic, dataset, unit, periodicity,
  reference period, methodology, relevance, limitations, notes,
  and licence URL.

YEARS
  Stores the annual periods used by the observations.
  Primary key: year.

DATA_SOURCES
  Identifies where observations came from.
  MANUAL_EXCEL identifies the downloaded workbook.
  WORLD_BANK_API is reserved for observations imported from the API.
  Primary key: source_id.

OBSERVATIONS
  Stores the actual country-indicator-year value.
  Composite primary key:
       (country_code, indicator_code, year)
  Foreign keys:
       country_code  -> countries.country_code
       indicator_code -> indicators.indicator_code
       year          -> years.year
       source_id     -> data_sources.source_id

Why the design was chosen:
  - Countries, indicators, years, and data sources are stored once rather
    than repeating descriptive information in every observation.
  - The observation table represents the central fact: a value for one
    indicator, country, and year.
  - The composite primary key prevents duplicate observations for the
    same country-indicator-year combination.
  - Foreign keys prevent observations from referring to missing country,
    indicator, year, or source records.
  - Indexes support common searches by indicator/year and by year.
  - DECIMAL(30,10) stores numeric values without using floating-point
    approximation in the database.
  - NULL preserves missing observations rather than incorrectly treating
    missing data as zero.

7. LATEST DATABASE CLASS DIAGRAM
----------------------------------------------------------------------

WORLD BANK WDI TRADE & MACROECONOMIC DATABASE
UML-STYLE CLASS DIAGRAM
======================================================================

+------------------------------+
|           COUNTRIES          |
+------------------------------+
| PK country_code : CHAR(3)    |
| UQ country_name : VARCHAR(100)|
+------------------------------+
               1
               |
               | country has observations
               |
              0..*
+--------------------------------------+
|             OBSERVATIONS             |
+--------------------------------------+
| PK, FK country_code : CHAR(3)        |
| PK, FK indicator_code : VARCHAR(30)  |
| PK, FK year : SMALLINT UNSIGNED      |
|      value : DECIMAL(30,10)          |
| FK   source_id : TINYINT UNSIGNED    |
|      loaded_at : TIMESTAMP           |
+--------------------------------------+
       0..*             0..*             0..*
          |                |                |
          | refers to      | refers to      | attributed to
          |                |                |
           1                1                1
+----------------------+ +----------------------+ +----------------------+
|      INDICATORS      | |        YEARS         | |     DATA_SOURCES     |
+----------------------+ +----------------------+ +----------------------+
| PK indicator_code    | | PK year              | | PK source_id         |
|    : VARCHAR(30)     | |    : SMALLINT        | |    : TINYINT UNSIGNED|
| indicator_name       | +----------------------+ | source_name          |
|    : VARCHAR(500)    |                          |    : VARCHAR(150)    |
| license_type         |                          | source_type : ENUM   |
| short_definition     |                          | source_description   |
| long_definition      |                          |    : TEXT             |
| source : TEXT        |                          +----------------------+
| topic : TEXT         |
| dataset : VARCHAR    |
| unit_of_measure      |
| periodicity          |
| reference_period     |
| aggregation_method   |
| statistical_methodology |
| development_relevance|
| limitations_exceptions |
| other_notes          |
| license_url : TEXT   |
+----------------------+

CARDINALITIES
----------------------------------------------------------------------
COUNTRIES     1 -------- 0..* OBSERVATIONS
INDICATORS    1 -------- 0..* OBSERVATIONS
YEARS         1 -------- 0..* OBSERVATIONS
DATA_SOURCES  1 -------- 0..* OBSERVATIONS

Every observation belongs to exactly one country, one indicator,
one year, and one data source. Each parent record can be linked to
zero or many observations.

KEY
----------------------------------------------------------------------
PK = Primary Key    FK = Foreign Key    UQ = Unique constraint


8. IMPORTING THE DATABASE WITH PHPMYADMIN
----------------------------------------------------------------------

1. Start the local web server and MySQL/MariaDB service (for example,
   through XAMPP, WAMP, or the environment used in class).
2. Open phpMyAdmin in the browser.
3. Choose the Import tab.
4. Select:
       database/wdi_trade_bi_phpmyadmin_corrected.sql
5. Keep the SQL format selected and start the import.
6. The script creates the wdi_trade_bi database and its five tables.
7. Select wdi_trade_bi in phpMyAdmin and confirm that all five tables
   are visible.
8. Open the SQL tab and run the validation queries below.

Validation queries:
       SELECT COUNT(*) FROM countries;
       SELECT COUNT(*) FROM indicators;
       SELECT COUNT(*) FROM years;
       SELECT COUNT(*) FROM observations;

Expected counts for this corrected manual-data SQL:
       countries     = 5
       indicators    = 65
       years         = 20
       observations  = 6500

To inspect source coverage:
       SELECT s.source_type, COUNT(*) AS total
       FROM observations o
       JOIN data_sources s ON s.source_id = o.source_id
       GROUP BY s.source_type;

The corrected SQL contains manual workbook observations only. The API
source is registered, but API output must be separately loaded before
WORLD_BANK_API observations will appear in the database.

9. TEAM DISCUSSION AND DECISION RECORD
----------------------------------------------------------------------

IMPORTANT:
The actual names of team members and their real conversation were not
provided. The following is a role-based summary of the decisions implied
by the submitted files and assignment requirements. It is not a
verbatim transcript. Replace role labels with real names and edit the
summary so it accurately reflects what your group discussed.

Discussion 1 - Choosing the theme
  Member A (research): Suggested a trade-focused theme because exports,
  imports, and trade balance can be compared across countries.
  Member B (analysis): Recommended adding GDP, inflation, debt, exchange
  rates, and labour indicators so trade patterns could be interpreted
  alongside broader economic conditions.
  Decision: Use a broad trade and macroeconomic theme with 65 indicators.
  Reason: A wider indicator set supports more meaningful comparisons
  than relying on only one or two headline measures.

Discussion 2 - Choosing countries
  Member A: Proposed keeping Algeria in the centre of the comparison.
  Member B: Suggested including nearby North African economies and
  selected European and Asian economies as comparison points.
  Decision: The manual workbook uses the five countries actually present:
  Algeria, China, France, Italy, and Tunisia. The API script is configured
  for ten countries by adding Morocco, Egypt, Türkiye, Spain, and Germany.
  Reason: This keeps the manually downloaded source factual while
  expanding the planned API comparison group.

Discussion 3 - Choosing the time period
  Member A: Recommended a consistent annual time range for all countries.
  Member B: Agreed that the same period makes country comparisons easier.
  Decision: The supplied workbook and API script use 2006-2025.
  Reason: The same 20-year window is configured in both supplied data
  sources. Limitation: this does not meet a strict 30-year requirement
  for Task 2, so earlier years should be downloaded if required.

Discussion 4 - Manual versus API collection
  Member A: Recommended manual Excel extraction to preserve a clear
  source file and make the selected data easy to inspect.
  Member B: Recommended a Python API script to automate retrieval and
  avoid manually downloading every indicator-country combination.
  Decision: Keep both collection methods.
  Reason: Manual extraction provides a reviewable reference dataset;
  API extraction provides repeatability and a larger ten-country scope.

Discussion 5 - Database structure
  Member A: Suggested storing all data in one large table.
  Member B: Recommended separating country, indicator, year, and source
  information from the numerical observations.
  Decision: Use five related tables and foreign-key constraints.
  Reason: The relational structure reduces repeated metadata, protects
  referential integrity, and makes the observations easier to query.

Discussion 6 - Missing values and validation
  Member A: Asked whether missing values should be entered as zero.
  Member B: Pointed out that zero is a real numeric value and must not
  mean "not available".
  Decision: Store unavailable values as SQL NULL and validate table
  counts after import.
  Reason: This avoids changing the meaning of the original data.

10. PROJECT FOLDER STRUCTURE
----------------------------------------------------------------------

WDI_Trade_BI/
|
+-- README.txt
|
+-- 01_Manual_Downloads/
|   +-- P_Data_Extract_From_World_Development_Indicators.xlsx
|
+-- 02_Programmatic_Extracts/
|   +-- json/                         (created by the API script)
|   +-- worldbank_trade_macro_10countries_2006_2025.csv
|                                      (created by the API script)
|
+-- 03_Scripts/
|   +-- extract_worldbank_api.py
|
+-- database/
|   +-- wdi_trade_bi_phpmyadmin_corrected.sql
|
+-- documentation/
    +-- wdi_trade_bi_class_diagram_latest.txt

The JSON folder and combined CSV are generated when the API script runs.
They are not represented as completed outputs until the script has been
executed successfully.

11. TEAM TASK ALLOCATION (EDIT TO MATCH YOUR REAL GROUP)
----------------------------------------------------------------------

Use this as a suggested allocation only; replace the roles with the
actual team members and tasks completed.

  Research and indicator selection:
    Review the WDI theme, select indicator IDs, and check metadata.

  Manual data collection:
    Download the DataBank workbook, check countries and years, and store
    the original file in 01_Manual_Downloads/.

  API development:
    Maintain and run the Python script, verify JSON/CSV outputs, and
    record any failed API requests.

  Database design:
    Maintain the SQL schema, load the data, and validate primary and
    foreign key relationships in phpMyAdmin.

  Documentation and quality control:
    Maintain this README, verify folder names, inspect output files,
    and prepare the final compressed submission.

12. KNOWN LIMITATIONS AND ITEMS TO VERIFY BEFORE SUBMISSION
----------------------------------------------------------------------

1. Manual time coverage:
   The supplied workbook has 20 years (2006-2025), while Task 2 asks
   for the last 30 years. Download additional years if the requirement
   is strictly enforced.

2. Manual country coverage:
   The supplied workbook has five countries. This meets the manual
   minimum of five countries.

3. API scope:
   The script is configured for 10 countries, 65 indicators, and 20
   years. Run it and verify all outputs before claiming completion.

4. Database/API integration:
   The SQL database contains the manual workbook observations. It
   registers WORLD_BANK_API as a source, but API results are not
   automatically imported into the database by the supplied script.
   A separate import/ETL step is needed to load the API CSV into SQL.

5. Discussion record:
   The discussion section is a role-based reconstruction, not a real
   transcript. Replace it with your team's actual decisions and names.

6. Reproducibility:
   Keep the original workbook, script, SQL file, and generated outputs
   in their designated folders. Do not submit empty output folders as
   proof that extraction succeeded.

13. DATA SOURCE AND LICENSING
----------------------------------------------------------------------

The dataset is based on World Bank World Development Indicators.
The metadata workbook records indicator-specific sources and licence
information. Check the licence and attribution conditions associated
with the indicators before redistributing the data.

Official portal:
  World Bank DataBank / World Development Indicators
  https://databank.worldbank.org/source/world-development-indicators

API documentation:
  https://datahelpdesk.worldbank.org/knowledgebase/articles/889392

======================================================================
END OF README
======================================================================
