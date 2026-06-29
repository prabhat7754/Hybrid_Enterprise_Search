import re


def split_text(text):
    """
    Split document into logical sections instead of fixed-size chunks.
    """

    # Normalize spaces
    text = re.sub(r"\n{2,}", "\n", text)

    headings = [
        "Community Details",
        "Payment Details",
        "Personal Details",
        "Present Address",
        "Permanent Address Details",
        "Essential Qualification Details",
        "Bank Details",
        "Person with benchmark disability",
        "Scribe Details",
        "Economically Backward Class",
        "Ex Servicemen Details",
        "Serving Railway Employee Details",
        "Choice of Language for Examination",
        "Application Submission Details",
        "Declaration"
    ]

    chunks = []

    current_chunk = ""

    for line in text.split("\n"):

        line = line.strip()

        if not line:
            continue

        if any(line.startswith(h) for h in headings):

            if current_chunk:
                chunks.append(current_chunk.strip())

            current_chunk = line

        else:
            current_chunk += "\n" + line

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks