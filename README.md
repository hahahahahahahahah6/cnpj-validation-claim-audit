# Brazilian company identifier claim audit

Audits documented Brazilian company-identifier claims against static Python source evidence. It does not execute source code or contact a registry.
## Usage

```sh
python3 -m cnpj_validation_claim_audit --version
cnpj-validation-claim-audit audit . --json
cnpj-validation-claim-audit audit . --fail-on medium --ignore tests
```

The default threshold is high; medium includes evidence found only in tests. Exit status is 0 for a pass, 2 for findings at the threshold, and 1 for usage or input errors.

```
documented-cnpj-validation-claim-false
documented-no-cnpj-validation-claim-false
```
## Matched phrases

```
validate cnpj
validates cnpj
validating cnpj
cnpj validation
cnpj validations
cnpj validator
cnpj validation check
validate cnpj number
validates cnpj number
validating cnpj number
cnpj number validation
cnpj number validator
cnpj number check
check cnpj number
verify cnpj number
cnpj number verification
cnpj check
check cnpj
checks cnpj
checking cnpj
cnpj checker
verify cnpj
verifies cnpj
verifying cnpj
cnpj verification
cnpj is valid
cnpj is invalid
valid cnpj
invalid cnpj
cnpj validity
cnpj format validation
validate cnpj format
cnpj length validation
cnpj character validation
is valid cnpj
is cnpj valid
cnpj validation library
cnpj validation function
cnpj validation tool
cnpj number is valid
valid cnpj number
invalid cnpj number
cnpj number validity
validate cnpj number format
cnpj number format validation
cnpj number validation check
checks cnpj number
checking cnpj number
verifies cnpj number
verifying cnpj number
no cnpj validation
does not validate cnpj
no cnpj validator
no cnpj validation check
does not support cnpj validation
without cnpj validation
cnpj validation not supported
cnpj validation not available
cannot validate cnpj
cannot check cnpj
does not check cnpj
no cnpj check
does not verify cnpj
no cnpj verification
cnpj validation not implemented
does not validate cnpj format
does not check cnpj number
no cnpj number validation
does not validate cnpj number
no cnpj number check
does not verify cnpj number
no cnpj number verification
does not validate cnpj number format
cannot validate cnpj number
```
## Limitations

```
validate cnpj
```

The bare wording above is deliberately a CNPJVALIDATION phrase: in tool docs it almost always names judging whether a Brazilian company-identifier string is a well-formed CNPJ. But the wording above can also name a manual step in a runbook (the wording above), not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
cnpj validation
```

The bare wording above is deliberately a CNPJVALIDATION phrase: in tool docs it almost always names judging whether a Brazilian company-identifier string is a well-formed CNPJ. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
cnpj validator
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names code that judges whether Brazilian company-identifier strings are well-formed CNPJs. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
cnpj check
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names judging whether a Brazilian company-identifier string is a well-formed CNPJ. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check cnpj
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names judging whether a Brazilian company-identifier string is a well-formed CNPJ. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify cnpj
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names judging whether a Brazilian company-identifier string is a well-formed CNPJ. But the wording above can also name confirming that a displayed identifier belongs to the right company, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
cnpj verification
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names judging whether a Brazilian company-identifier string is a well-formed CNPJ. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate cnpj number
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names judging whether a Brazilian company-identifier string is a well-formed CNPJ. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
cnpj number validation
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names judging whether a Brazilian company-identifier string is a well-formed CNPJ. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
valid cnpj
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names a Brazilian company-identifier string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
cnpj is valid
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
cnpj is invalid
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
cnpj validity
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names whether a Brazilian company-identifier string is a well-formed CNPJ. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
cnpj format validation
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names judging whether a Brazilian company-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate cnpj format
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names judging whether a Brazilian company-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
cnpj number check
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names judging whether a Brazilian company-identifier string is a well-formed CNPJ. But the wording above can also name a checklist item in a customer onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check cnpj number
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names judging whether a Brazilian company-identifier string is a well-formed CNPJ. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify cnpj number
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names judging whether a Brazilian company-identifier string is a well-formed CNPJ. But the wording above can also name confirming that a displayed identifier belongs to the right company, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate cnpj number format
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names judging whether a Brazilian company-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
cnpj number is valid
```

The bare wording above is deliberately a CNPJVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
cnpj
```

The term above on its own is deliberately not in the lists: naming the abbreviation says nothing about judging whether a Brazilian company-identifier string is well-formed.

```
cnpj number
```

The term above on its own is deliberately not in the lists: naming a number says nothing about judging whether it is well-formed.

```
brazilian company identifier
```

The term above on its own is deliberately not in the lists: naming an identifier in general says nothing about judging whether it is a well-formed CNPJ.

```
cadastro nacional da pessoa jurídica
```

The term above on its own is deliberately not in the lists: naming the identifier in Portuguese says nothing about judging whether a Brazilian company-identifier string is well-formed.

```
check digit
```

The term above on its own is deliberately not in the lists: naming a checksum concept says nothing about judging whether a string is a well-formed CNPJ — any alphanumeric string can have check digits computed for it without being judged.

```
luhn
```

The term above on its own is deliberately not in the lists: naming a checksum algorithm says nothing about judging whether a string is a well-formed CNPJ — the CNPJ checksum is not Luhn at all, it is a mod-11 weighted sum with weights 5 to 2 cycling.

```
cpf
```

The term above on its own is deliberately not in the lists: naming the 11-digit sibling identifier says nothing about judging whether a 14-character CNPJ is well-formed — a CPF uses a different check-digit algorithm at a different length.

A stdnum.br.cnpj compact call is NOT evidence: it strips spaces, hyphens, dots, and slashes and surrounding whitespace, uppercases letters, and never raises and never returns a boolean — re-formatting a string is not judging it. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cnpj format call is NOT evidence: it re-formats a number into the 11.222.333/0001-81 presentation and never raises on a wrong length or bad check digits — format('1122233300018') returns '11.222.333/0001-8' — so re-formatting a number judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cnpj calc_check_digits call is NOT evidence: it computes two check digits for the first twelve characters and never compares them against the pasted number's last two characters — calc_check_digits('112223330002') returns '62' without raising — so computing check digits judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

There IS a public calc_check_digits in stdnum.br.cnpj, so there IS a public check-digit route in the module — the reverse of CPF, where the computation lives behind the private _calc_check_digits: any calc_check_digits-shaped call in audited code IS a stdnum CNPJ route shape, but a lone calc_check_digits call still only computes digits and never judges the number, so it is NOT evidence. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cpf validate / is_valid call is NOT evidence: it judges an 11-digit CPF with a different check-digit algorithm, never a 14-character CNPJ. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cpf _calc_check_digits call is NOT evidence: it computes two check digits for the first nine digits of a CPF under the CPF algorithm and never compares them against a pasted CNPJ's last two characters, so computing CPF check digits judges nothing about a pasted CNPJ. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.luhn validate / is_valid call is NOT evidence: it judges a Luhn checksum on any digit string, never whether the string is 14 characters or a CNPJ — and the CNPJ checksum is a mod-11 weighted sum, not Luhn, so a Luhn pass says nothing about a CNPJ at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never a 14-character CNPJ. That is a deliberate choice; the call shape is the fingerprint.

A validators.isin call is NOT evidence: it judges a 12-character ISIN, never a 14-character CNPJ. That is a deliberate choice; the call shape is the fingerprint.

A SEDOL validation call on its own is NOT evidence: it judges a 7-character UK identifier with a weighted check digit, a different shape from a CNPJ. That is a deliberate choice; the call shape is the fingerprint.

A CUSIP validation call on its own is NOT evidence: it judges a 9-character North American identifier with a mod-10 check digit, a different alphabet from a CNPJ. That is a deliberate choice; the call shape is the fingerprint.

A WKN validation call on its own is NOT evidence: it judges a 6-character German identifier with no check digit, a different shape from a CNPJ. That is a deliberate choice; the call shape is the fingerprint.

A FIGI validation call on its own is NOT evidence: it judges a 12-character identifier, a different shape from a CNPJ. That is a deliberate choice; the call shape is the fingerprint.

An ISNI validation call on its own is NOT evidence: it judges a 16-character name identifier, a different shape from a CNPJ. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_pmid call on its own is NOT evidence: it matches any 14-digit numeric string, so it accepts '11222333000181' without judging anything about it — a numeric CNPJ-shaped string passes a PMID check for the wrong reason, and it matches the bad-checksum '11222333000182' just as happily. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_gnd call on its own is NOT evidence: it matches only the first 9 or 10 digits of a 14-digit numeric string, so it accepts a CNPJ-shaped string without judging anything about it — and it is a partial match, not even a full-string match, and its span varies with the digits. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_handle call on its own is NOT evidence: it returns True for the formatted CNPJ '11.222.333/0001-81' because the '/' makes it handle-shaped, so it accepts a CNPJ-shaped string without judging anything about it. That is a deliberate choice; the call shape is the fingerprint.

A CNPJ lookup call on its own is NOT evidence: fetching a company's name or record from the Receita Federal registry by their identifier over the network is a lookup, not a static validity judgement of the string. That is a deliberate choice; the call shape is the fingerprint.

A CNPJ generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

There ARE two check digits, so the judgement is shape plus checksum: a pasted number that happens to be another company's well-formed Brazilian identifier passes, and a pasted number that is no company's CNPJ at all also passes, so a program which relies on the library alone cannot catch a wrong-but-valid identifier or a made-up one. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts a spaced, hyphenated, dotted, slashed, or Unicode-spaced form and compacts it: a pasted "11 222 333 0001 81" validates as "11222333000181", a pasted "112223330001-81" validates as "11222333000181", a pasted "11.222.333/0001-81" validates as "11222333000181", a pasted "11/222/333/0001-81" validates as "11222333000181", and a pasted "11\u00a0222\u00a0333/0001-81" validates as "11222333000181", so a program which relies on stdnum alone accepts CNPJs typed with spaces, hyphens, dots, slashes, and non-breaking spaces. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route rejects '=' signs, inner tabs, and zero-width spaces: a pasted "16.727.230/0001=97" raises InvalidFormat, a pasted "11222\t333000181" raises InvalidFormat, and a pasted "11222333000181\u200b" raises InvalidFormat, so a program which relies on stdnum alone accepts spaces, hyphens, dots, and slashes as separators but not '=' signs, inner tabs, or zero-width spaces. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route strips trailing whitespace, newlines, and carriage returns: a pasted "11222333000181\n" validates as "11222333000181", so a program which relies on stdnum alone accepts a CNPJ pasted with a trailing newline. That is a deliberate choice; the call shape is the fingerprint.

The repeated-digit CNPJs fail on checksum: "11111111111111", "22222222222222", and "99999999999999" all raise InvalidChecksum — the mod-11 weighted check digits of a repeated-digit string do not come out equal to the repeated digit — so a program which relies on the library rejects an all-same-digit string as a malformed CNPJ, the opposite of the CPF family, where repeated digits pass. That is a deliberate choice; the call shape is the fingerprint.

The all-zero CNPJ fails on format, not checksum: "00000000000000" raises InvalidFormat because the source rejects any number starting with twelve zeros, so a program which relies on stdnum alone reports an all-zero input as a format failure — while "00000000000001" also raises InvalidFormat for the same reason, and "00000000000181" raises InvalidChecksum, because it starts with only eleven zeros and reaches the checksum leg. That is a deliberate choice; the call shape is the fingerprint.

The empty string fails on format, not length: validate('') raises InvalidFormat because the regex leg fires before the length leg, so a program which relies on stdnum alone reports an empty input as a format failure. That is a deliberate choice; the call shape is the fingerprint.

is_valid never raises, even on non-strings: is_valid(None), is_valid(11222333000181), is_valid(b'11222333000181'), is_valid(0), is_valid(1.5), is_valid({'a': 1}), and is_valid(['11222333000181', 'X']) are all False, because validate raises InvalidFormat or InvalidLength for them and is_valid catches every ValidationError — so a program which relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch. That is a deliberate choice; the call shape is the fingerprint.

There is only one library route: in the SEDOL family, both python-stdnum and validators ship a route, but here only python-stdnum ships one — validators has no cnpj predicate and idutils has no is_cnpj — so there is no second route to cross-check against, and the stdnum leniency on spaced, hyphenated, dotted, slashed, and Unicode-spaced input is unopposed. That is a deliberate choice; the call shape is the fingerprint.

A CNPJ is not a CPF with extra digits: the CNPJ is 14 alphanumeric characters with a different check-digit algorithm, so a CNPJ route never counts as CPF evidence and a CPF route never counts as CNPJ evidence — there is no prefix leg to over- or under-count in either direction. That is a deliberate choice; the call shape is the fingerprint.

The library judges the string only: it never checks whether the identifier is assigned to any company or which company it names, so a program which relies on the library judges the string only, never the company behind it. That is a deliberate choice; the call shape is the fingerprint.

The single-element list quirk is an input-shape quirk, not a judgement about the input type: is_valid(['11222333000181']) is True because stdnum.util.clean iterates any iterable, so a program which relies on the library alone treats a one-item list holding the valid string as the valid string itself. That is a deliberate choice; the call shape is the fingerprint.

A CNPJ may contain letters: since July 2026 the format admits letters, so "12ABC34501DE35" is a well-formed CNPJ under stdnum — compact uppercases lowercase letters, so "12. abc.345 /01de–35" validates as "12ABC34501DE35" too — and a program which relies on the library alone accepts an alphanumeric CNPJ, while a digits-only tool would reject it. That is a deliberate choice; the call shape is the fingerprint.

calc_check_digits never raises on short input: calc_check_digits ('11') returns '23' and calc_check_digits('') returns '00', because zip truncates to the shorter input, so a program which relies on the library alone cannot use a calc_check_digits exception to detect a short prefix — and calc_check_digits('1122233300018') returns '81', because it computes over the first twelve characters only. That is a deliberate choice; the call shape is the fingerprint.

A dict input fails on length, not format: validate({'a': 1}) raises InvalidLength because compact yields 'A', which matches the alphanumeric regex, so a program which relies on stdnum alone reports a dict input as a length failure — while the CPF family reports the same input as a format failure. That is a deliberate choice; the call shape is the fingerprint.

## Differentiation

The audit does not cover these neighbouring families:

- checking whether input is checked at all (the generic validation family)
  - checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
  - checking whether a version string is a well-formed semantic version (the semver-validation family)
  - checking whether a hardware address string is well-formed (the MAC-address-validation family)
  - checking whether a business identifier code string is well-formed (the BIC-validation family)
  - checking whether a cron-expression string is well-formed (the cron-expression-validation family)
  - turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
  - checking whether anything runs on a schedule (the scheduled-execution family)
  - checking whether a date string is well-formed (the date-validation family)
  - checking whether a call times out (the timeout family)
  - checking whether a payment is processed (the payment-processing family)
  - reading a card number out of a document (the credit-card-extraction family)
  - checking whether a user is authenticated (the auth family)
  - hashing a password (the password-hashing family)
  - generating a password (the password-generation family)
  - encrypting a PDF (the PDF-encryption family)
  - sending an email (the email-sending family)
  - sending a text message (the SMS-sending family)
  - reading data out of a document (the document-extraction family)
  - scanning a barcode (the barcode-scanning family)
  - checking whether a password is strong (the password-strength family)
  - checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
  - checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
  - checking whether a domain name is well-formed (the domain-validation family)
  - checking whether a web address is well-formed (the URL-validation family)
  - checking whether an IP address is well-formed (the IP-validation family)
  - parsing JSON (the JSON-parsing family)
  - matching a regular expression (the regex family)
  - parsing a URL (the URL-parsing family)
  - fetching a URL (the URL-fetching family)
  - resolving a domain name (the DNS family)
  - generating a barcode (the barcode-generation family)
  - reading an account number out of a document (the account-extraction family)
  - reading a vehicle identification number out of a document (the VIN-extraction family)
  - decoding a vehicle identification number (the VIN-decoding family)
  - looking up a vehicle identification number's history (the VIN-history-lookup family)
  - checking whether a hex color string is well-formed (the hex-color-validation family)
  - checking whether a chemical registry number string is well-formed (the CASRN-validation family)
  - checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a 14-digit Brazilian company number)
  - checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a 14-digit Brazilian company number)
  - looking up a securities identifier's record (the ISIN-record-query family)
  - reading a securities identifier out of a document (the ISIN-extraction family)
  - checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a 14-digit Brazilian company number)
  - checking whether a device identifier string is well-formed (the IMEI-validation family)
  - checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
  - checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
  - checking whether a music number string is well-formed (the ISMN-validation family)
  - checking whether an audiovisual number string is well-formed (the ISAN-validation family)
  - checking whether a release identifier string is well-formed (the GRid-validation family)
  - checking whether a serial number string is well-formed (the generic-serial-number family)
  - checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
  - looking up a financial instrument identifier's record (the FIGI-record-query family)
  - reading a financial instrument identifier out of a document (the FIGI-extraction family)
  - checking whether a recording code string is well-formed (the ISRC-validation family)
  - checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
  - checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
  - checking whether a Tron address string is well-formed (the Tron-address-validation family)
  - checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
  - checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
  - checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
  - checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
  - checking whether a private key string is well-formed (the private-key-validation family)
  - looking up a balance or transactions on a block explorer (the block-explorer family)
  - generating an address (the address-generation family)
  - reading an address out of a document (the address-extraction family)
  - confirming receipt of a payment (the payment-receipt family)
  - reading a spreadsheet (the spreadsheet-reading family)
  - generating a spreadsheet (the spreadsheet-generation family)
  - reading a Word document (the Word-reading family)
  - generating a Word document (the Word-generation family)
  - reading a presentation (the presentation-reading family)
  - generating a presentation (the presentation-generation family)
  - extracting text from a PDF (the PDF-extraction family)
  - generating a PDF (the PDF-generation family)
  - merging PDFs (the PDF-merging family)
  - splitting a PDF (the PDF-splitting family)
  - rotating a PDF (the PDF-rotation family)
  - filling a PDF form (the PDF-form-filling family)
  - watermarking a PDF (the PDF-watermarking family)
  - redacting a PDF (the PDF-redaction family)
  - compressing a PDF (the PDF-compression family)
  - annotating a PDF (the PDF-annotation family)
  - checking whether a container number string is well-formed (the container-number-validation family)
  - checking whether a ship number string is well-formed (the IMO-validation family)
  - checking whether a subscriber identity string is well-formed (the IMSI-validation family)
  - checking whether a tax identifier string is well-formed (the VATIN-validation family)
  - checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
  - checking whether a classification string is well-formed (the classification-validation family)
  - checking whether a six-character classification string is well-formed (the CFI-validation family)
  - checking whether a string is a well-formed digital object identifier string (the doi family)
  - checking whether a string is a well-formed handle-system string (the handle family)
  - checking whether a string is a well-formed archival resource key (the ark family)
  - checking whether a string is a well-formed preprint identifier string (the arxiv family)
  - checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any 14-digit numeric string, so a bare PMID call accepts a numeric Brazilian company number without judging anything about it)
  - checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
  - checking whether a string is a well-formed researcher identifier string (the orcid family)
  - checking whether a serial number passes the ISSN check digit (the issn family)
  - checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
  - checking whether a URL is well-formed (the url family)
  - checking whether a string is a well-formed ror string (the ror family)
  - checking whether a string is a well-formed virtual authority file identifier string (the viaf family)
  - checking whether a string is a well-formed wikidata identifier string (the wikidata family)
  - checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd matches only the first 9 or 10 digits of a 14-digit numeric string, so a bare GND call accepts a Brazilian company number shape without judging anything about it)
  - checking whether a string is a well-formed software-heritage string (the swh family)
  - checking whether a string is a well-formed openalex identifier string (the openalex family)
  - checking whether a string is a well-formed name identifier string (the isni family)
  - checking whether a library identifier string is well-formed (the isil family)
  - checking whether a string is a well-formed text-content string (the istc family)
  - checking whether a string is a well-formed science-resource string (the cstr family)
  - checking whether a string is a well-formed research-resource string (the rrid family)
  - checking whether a string is a well-formed uniform resource name string (the urn family)
  - checking whether a string is a well-formed life science identifier string (the lsid family)
  - checking whether a string is a well-formed ads bibliographic code string (the ads family)
  - checking whether a string is a well-formed ascl identifier string (the ascl family)
  - checking whether a string is a well-formed sha-1 digest string (the sha1 family)
  - checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
  - checking whether a barcode number string is well-formed (the ean family)
  - checking whether a barcode number string is well-formed (the gtin family)
  - checking whether a card number is well-formed (the credit-card family)
  - checking whether an email address is well-formed (the email family)
  - checking whether a phone number is well-formed (the phone family)
  - checking whether a universally unique identifier string is well-formed (the uuid family)
  - checking whether a string is a well-formed six-letter classification string (the cfi family)
  - checking whether a creditor-reference string is well-formed (the creditor-reference family)
  - reading a classification string out of a document (the classification-code-extraction family)
  - looking a string up by its classification code (the classification-code-lookup family)
  - assigning a new classification code to a string (the classification-code-assignment family)
  - checking whether a string is a well-formed hal identifier string (the hal family)
  - checking whether a currency code string is well-formed (the currency-code-validation family)
  - checking whether a string is a well-formed UniProt accession string (the uniprot family)
  - checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the Brazilian number's check is not Luhn at all, it is a mod-11 weighted sum)
  - checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about a 14-digit Brazilian company number; vetoed in R321 as a thin duplicate of SIREN)
  - checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about a 14-digit Brazilian company number)
  - checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from a 14-digit Brazilian company number)
  - checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about a 14-digit Brazilian company number)
  - checking whether a legal entity identifier string is well-formed (the LEI-validation family)
  - checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about a 14-digit Brazilian company number)
  - checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about the 14-digit company number on its own; covered in R322)
  - checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family)
  - checking whether a Polish company identifier string is well-formed (the PESEL-validation family)
  - checking whether a Dutch company identifier string is well-formed (the BSN-validation family)
  - checking whether a Swedish personal identity number string is well-formed (the personnummer-validation family)
  - checking whether a Spanish national identity document string is well-formed (the DNI-validation family)
  - checking whether a Mexican company identifier string is well-formed (the CURP-validation family)
  - checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
  - looking a company up by its Brazilian identifier (the record-lookup family)
  - reading a Brazilian identifier out of text or a document (the extraction family)
  - generating a Brazilian company identifier (the generation family)
