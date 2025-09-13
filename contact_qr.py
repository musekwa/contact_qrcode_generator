
#!/usr/bin/env python3
"""
contact_qr.py

Generate QR codes for:
- vCard contacts (name, org, phone, email, address, title, website)
- email-only (mailto)

Usage examples:
  python3 contact_qr.py --mailto mateusjcome@gmail.com -o ~/Desktop/email-qr.png
  python3 contact_qr.py --vcard --name "Mateus Jose Come" --org "IAM - IP | Dpt. of Crop Protection and Biotechnology"       --email mateusjcome@gmail.com --phone +258843692327 -o ~/Desktop/contact-qr.png

This script requires the 'qrcode' and 'Pillow' libraries.
"""

import argparse
import os
from textwrap import dedent

import qrcode


def build_vcard(
    full_name: str,
    organization: str = "",
    email: str = "",
    phone: str = "",
    title: str = "",
    street: str = "",
    city: str = "",
    region: str = "",
    postal_code: str = "",
    country: str = "",
    website: str = "",
) -> str:
    # Derive N: Family;Given from full name if possible
    family_name = ""
    given_name = full_name
    if " " in full_name:
        parts = full_name.split()
        family_name = parts[-1]
        given_name = " ".join(parts[:-1])
    n_line = f"N:{family_name};{given_name};;;"

    fields = [
        "BEGIN:VCARD",
        "VERSION:3.0",
        n_line,
        f"FN:{full_name}",
    ]
    if organization:
        fields.append(f"ORG:{organization}")
    if title:
        fields.append(f"TITLE:{title}")
    if email:
        fields.append(f"EMAIL;TYPE=INTERNET;TYPE=WORK:{email}")
    if phone:
        phone_compact = phone.replace(" ", "")
        fields.append(f"TEL;TYPE=CELL,VOICE:{phone_compact}")
    if any([street, city, region, postal_code, country]):
        adr = ";".join([
            "",  # PO Box
            "",  # Extended
            street or "",
            city or "",
            region or "",
            postal_code or "",
            country or "",
        ])
        fields.append(f"ADR;TYPE=WORK:{adr}")
    if website:
        fields.append(f"URL:{website}")
    fields.append("END:VCARD")
    return "\n".join(fields)


def save_qr(data: str, output_path: str) -> str:
    img = qrcode.make(data)
    output_path = os.path.expanduser(output_path)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    img.save(output_path)
    return output_path


def main():
    parser = argparse.ArgumentParser(description="Generate QR codes for contacts or mailto links")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--mailto", help="Email address to encode as mailto link")
    group.add_argument("--vcard", action="store_true", help="Create vCard contact QR")

    parser.add_argument("-o", "--output", default="~/Desktop/qr.png", help="Output file path (PNG)")

    # vCard fields
    parser.add_argument("--name", help="Full name (required for vCard)")
    parser.add_argument("--org", default="", help="Organization")
    parser.add_argument("--title", default="", help="Job title")
    parser.add_argument("--email", default="", help="Email address")
    parser.add_argument("--phone", default="", help="Phone number with country code")
    parser.add_argument("--street", default="", help="Street address")
    parser.add_argument("--city", default="", help="City")
    parser.add_argument("--region", default="", help="State/Region/Province")
    parser.add_argument("--postal", default="", help="ZIP/Postal code")
    parser.add_argument("--country", default="", help="Country")
    parser.add_argument("--website", default="", help="Website URL")

    args = parser.parse_args()

    if args.mailto:
        data = f"mailto:{args.mailto}"
        out = save_qr(data, args.output)
        print(out)
        return

    if args.vcard:
        if not args.name:
            parser.error("--name is required when using --vcard")
        vcard = build_vcard(
            full_name=args.name,
            organization=args.org,
            email=args.email,
            phone=args.phone,
            title=args.title,
            street=args.street,
            city=args.city,
            region=args.region,
            postal_code=args.postal,
            country=args.country,
            website=args.website,
        )
        out = save_qr(vcard, args.output)
        print(out)
        return


if __name__ == "__main__":
    main()
