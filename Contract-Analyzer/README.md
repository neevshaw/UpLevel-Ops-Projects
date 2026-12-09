# Contract Analyzer

An AI contract-review assistant built for UpLevel Ops. A user talks to a Custom GPT, uploads a contract (`.docx` or `.pdf`), and gets back a Word document with **tracked-change redlines and margin comments** that follow the client's legal playbook. Inserted and replacement text keeps the original run formatting (bold, italic, underline, font size).

## How it works

The GPT drives a four-step workflow by calling two AWS Lambda functions through API Gateway:

1. **Upload**: The GPT sends the user to an upload page served by `wordDocGenerator`. The file is normalized (collapsed whitespace in runs) and stored in S3 under an `upload_id`.
2. **Screening**: `helper` pulls the document text from S3 and asks the model to check it against a list of legal-review triggers (contract value, term length, data sharing, restrictive covenants, governing law, etc.). Result: `green` (deliver as-is) or `red` (generate redlines).
3. **Redline plan**: For red contracts, `helper` returns the document in ~1000-word chunks (`cursor` paging). The GPT proposes edits for each chunk using the redline rules embedded in the prompt.
4. **Apply redlines + deliver**: `helper` fuzzy-matches each edit's anchor text back to the original document (`rapidfuzz`), then calls `wordDocGenerator`, which writes the edits into the `.docx` as real Word tracked insertions/deletions with comments and returns a download link.

```
Custom GPT --> API Gateway --> helper (Lambda, container)
                    |              |  OpenAI API
                    |              +--> wordDocGenerator /editFileUpload
                    +------------> wordDocGenerator (Lambda, container) <--> S3
```
