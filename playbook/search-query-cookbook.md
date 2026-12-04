# Search query cookbook

Substitute placeholders after phase 1. Searching the short brand name before you know the legal name is how lookalikes get into the report.

| Placeholder | Meaning |
| --- | --- |
| `<COMPANY>` | Brand on the site |
| `<LEGAL_NAME>` | Locked legal name, with suffix |
| `<DOMAIN>` | Registrable domain |
| `<FOUNDER>` | One person, already disambiguated |
| `<STATE>` | Formation state or operating state, and say which |
| `<CITY>` | Office city |
| `<ROLE>` | Hire-mode title |

Add `-<LOOKALIKE>` or the city when the first page of results is the wrong entity.

Record empty searches in Gaps with the query text and the date. A zero is a result.

## Start here

```text
"<LEGAL_NAME>" "<STATE>" (Inc OR LLC OR Corp OR Ltd)
"<COMPANY>" "<CITY>" (about OR company OR address) -jobs
"<DOMAIN>"
```

## People

```text
site:linkedin.com/in "<COMPANY>"
site:linkedin.com/in "<FOUNDER>"
site:linkedin.com/company "<COMPANY>"
"<COMPANY>" ("joined" OR "welcome to" OR "last day" OR "new role")
"<FOUNDER>" (CEO OR founder OR "stepping down")
```

## Stability and sentiment

```text
"<COMPANY>" layoffs OR "laid off"
"<COMPANY>" (layoffs OR "laid off" OR "reduction in force" OR restructuring)
site:reddit.com "<COMPANY>"
site:reddit.com "<COMPANY>" (interview OR layoff OR culture)
site:glassdoor.com "<COMPANY>" reviews
site:teamblind.com "<COMPANY>"
"<LEGAL_NAME>" WARN "<STATE>"
```

## Legal and filings

```text
"<FOUNDER>" lawsuit OR sued
"<LEGAL_NAME>" (lawsuit OR sued OR plaintiff OR defendant)
"<LEGAL_NAME>" "Form D" OR "Notice of Exempt Offering"
site:sec.gov "<LEGAL_NAME>"
"<LEGAL_NAME>" (lien OR judgment OR debarred)
"<COMPANY>" ("data breach" OR "notice of breach")
```

## Product, press, and paper

```text
site:<DOMAIN> (customers OR pricing OR docs OR careers)
filetype:pdf "<COMPANY>" proposal OR RFP
filetype:pdf "<COMPANY>" (proposal OR RFP OR "past performance")
"<COMPANY>" ("case study" OR "press release" OR sponsored)
"<COMPANY>" (FedRAMP OR UEI OR CAGE OR "past performance")
```

## Government systems to open directly

Do not rely on a web snippet for these. Open the search form and type the legal name.

| System | What you type |
| --- | --- |
| SAM.gov | Legal name, then UEI if you have it |
| USAspending | Legal name and UEI |
| FPDS | Legal name and CAGE |
| SBIR.gov | Legal name |
| EDGAR | Legal name, filter to Form D |
| CourtListener | Legal name, then founder name plus city |
| USPTO TSDR | Brand and legal name |
| OpenCorporates | Legal name, then filter by state |
| Wayback | `https://web.archive.org/web/*/https://<DOMAIN>` |
| ICANN lookup | Domain |

## Query habits

- Quote the phrase you care about. Unquoted searches drift into the lookalike.
- One claim per query. A query that ORs ten scandals is hard to log when it hits.
- When a result is a job board for the same name, log it under lookalikes and exclude it.
- Prefer the registry, the docket, or the award row over a page that summarizes it.
- Do not use dorks to find personal contact details, home addresses, or non-public documents.
