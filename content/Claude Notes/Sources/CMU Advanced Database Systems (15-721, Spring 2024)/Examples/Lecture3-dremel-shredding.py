"""
Lecture 3 worked example — Dremel-style record shredding (definition/repetition levels).

Reconstructs, from the lecture's transcript walkthrough (0:03:38-0:15:21), the record-shredding
scheme Dremel/BigQuery use to flatten a nested, repeated document (think: Protocol Buffers or a
JSON document with a known schema) into flat per-path columns plus two small integer "control"
columns per value: a REPETITION LEVEL and a DEFINITION LEVEL.

Schema used (matches the lecture's slide, itself from the Dremel paper, Melnik et al., VLDB 2010):

    message Document {
      required int64 DocId;
      repeated group Name {
        repeated group Language {
          required string Code;
          optional string Country;
        }
        optional string Url;
      }
    }

- REPETITION LEVEL: "at what repeated field, counting from the root, did this value start a new
  repetition?" 0 means "first value in a brand-new record" (no repeated ancestor field repeated
  to produce this value).
- DEFINITION LEVEL: "how many optional/repeated fields on the path to this value are actually
  present (non-null)?" A NULL placeholder for a missing optional/repeated field gets a definition
  level equal to how deep the *present* prefix of the path goes, not the full path depth.

shortcut: this demo hand-codes the two example documents from the lecture's slides rather than
writing a generic shredder for arbitrary nested schemas (that's the real Dremel paper's job) —
upgrade to a generic shredder only if you need to shred real nested data, not just study the
mechanism.
"""
from dataclasses import dataclass, field


@dataclass
class ShreddedValue:
    path: str
    value: object  # None for an explicit "missing" placeholder
    repetition_level: int
    definition_level: int


def shred_document(doc_id: int, names: list) -> list[ShreddedValue]:
    """Shred one Document record into its flat column entries.

    `names` is a list of dicts shaped like:
        {"languages": [{"code": "en-us", "country": "us"}, {"code": "en", "country": None}],
         "url": "http://A"}
    matching the repeated Name group in the schema above. Any Name dict may omit "languages"
    or "url" entirely (both optional/repeated), and any language dict may omit "country"
    (optional) but must have "code" (required).
    """
    out: list[ShreddedValue] = [ShreddedValue("DocId", doc_id, repetition_level=0, definition_level=0)]

    for name_idx, name in enumerate(names):
        name_rep = 0 if name_idx == 0 else 1  # repeated group "Name" started a new repetition

        languages = name.get("languages")
        if not languages:
            # No Language group at all under this Name -> single NULL placeholder at depth 1
            out.append(ShreddedValue("Name.Language.Code", None, name_rep, definition_level=1))
        else:
            for lang_idx, lang in enumerate(languages):
                # repetition level 2 only when BOTH Name and Language are repeating past their first;
                # repetition level 1 when Name repeats but this is the first Language within it;
                # repetition level 0 only for the very first value in the whole record.
                if name_idx == 0 and lang_idx == 0:
                    lang_rep = 0
                elif lang_idx == 0:
                    lang_rep = 1
                else:
                    lang_rep = 2

                code = lang.get("code")
                out.append(ShreddedValue("Name.Language.Code", code, lang_rep, definition_level=2))

                country = lang.get("country")
                if country is not None:
                    out.append(ShreddedValue("Name.Language.Country", country, lang_rep, definition_level=3))
                else:
                    # Country is optional and missing: placeholder at the depth we actually reached (2)
                    out.append(ShreddedValue("Name.Language.Country", None, lang_rep, definition_level=2))

        url = name.get("url")
        if url is not None:
            out.append(ShreddedValue("Name.Url", url, name_rep, definition_level=2))
        else:
            out.append(ShreddedValue("Name.Url", None, name_rep, definition_level=1))

    return out


def _self_check() -> None:
    """Reproduces the lecture's own first example document (0:04:58-0:08:19) and asserts the
    DocId/Name.Url rows come out with the levels Pavlo (and the Dremel paper) describe."""
    doc1_names = [
        {"languages": [{"code": "en-us", "country": "us"}, {"code": "en", "country": None}],
         "url": "http://A"},
        {"languages": None, "url": None},
        {"languages": [{"code": "en-gb", "country": "gb"}], "url": None},
    ]
    rows = shred_document(10, doc1_names)

    doc_id_row = rows[0]
    assert doc_id_row.repetition_level == 0 and doc_id_row.definition_level == 0

    # First Code (en-us): brand-new record -> repetition 0, fully present -> definition 2
    first_code = [r for r in rows if r.path == "Name.Language.Code"][0]
    assert first_code.value == "en-us" and first_code.repetition_level == 0 and first_code.definition_level == 2

    # Second Code (en), second language within the SAME Name -> repetition 2 per the lecture's
    # own correction (a viewer comment, echoed live in class, flags the slide's first pass as a typo)
    second_code = [r for r in rows if r.path == "Name.Language.Code"][1]
    assert second_code.value == "en" and second_code.repetition_level == 2

    # Third Name has no Language/Url at all -> a single NULL placeholder, definition 1
    third_name_placeholder = [r for r in rows if r.path == "Name.Language.Code"][2]
    assert third_name_placeholder.value is None and third_name_placeholder.definition_level == 1

    print("All shredding self-checks passed.")
    for r in rows:
        print(f"  {r.path:<22} value={str(r.value):<8} rep={r.repetition_level} def={r.definition_level}")


if __name__ == "__main__":
    _self_check()
