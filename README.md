[Reading 27 lines from start (total: 27 lines, 0 remaining)]

﻿# LogicFast Day 6 — APIs & Webhooks: Mock Data, Real Understanding

Local-only booking webhook simulation demonstrating JSON payloads, validation, accepted/rejected routing, and human-reviewed summary records.

## Run
Requires Python 3.10 or newer. No third-party packages are required.
Run: python src\validate_payloads.py
Tests: python -m unittest discover -s tests -v

## Expected result
- 5 JSON payloads read
- 3 accepted summary records in accepted/
- 2 rejected original payloads in rejected/
- One _reason.txt file for each rejected payload
- 8 automated tests pass

## Folder guide
payloads/ — five fictional incoming booking payloads
src/ — Python validation and transformation script
accepted/ — clean summary JSON records for human review
rejected/ — original invalid payloads and rejection reasons
diagram/ — labelled SVG data-flow diagram
documentation/ — plain-language explanation
tests/ — repeatable validation tests

## Safety and scope
Names and phone numbers are fictional test data. The exercise uses local files only. It does not connect to an API, webhook endpoint, spreadsheet, messaging service, or calendar. No API keys or credentials are required. Accepted summaries are drafts and require human review.