[Reading 16 lines from start (total: 16 lines, 0 remaining)]

﻿# Day 6 — APIs and Webhooks in Plain Words

## What is an API?
An API is a defined way for one software system to ask another system for information or request an operation. Think of a service counter: the caller provides information in an agreed format, and the other system responds according to its rules.

## What is a webhook?
A webhook is an automatic notification sent by one system to another when an event happens. Instead of repeatedly asking whether something new has happened, the receiving system is notified and gets a data payload. Here, local JSON files simulate what a booking form could send to a webhook when someone submits a booking.

## Why validate before automating?
Incoming data can be incomplete, incorrectly typed, or impossible. If an automation trusts it without checking, it could create a wrong booking, send a confusing message, or put bad information into a spreadsheet. Validation checks required fields, expected types, and sensible dates before the next step uses the data.

## Examples from these files
booking_04.json is missing the required notes field, so the validator rejects it and writes booking_04_reason.txt. booking_05.json sends guests as the word "two" instead of an integer, so it is rejected with a type error. A valid file such as booking_01.json becomes a clean summary under accepted/. That summary is marked as pending human review. Nothing is sent, booked, or added to a live service.

## What could happen next?
A real workflow could pass an accepted summary to a spreadsheet, prepare a message draft, or prepare a calendar draft. A person should review the details before any real-world action. Rejected data should be corrected and submitted again.