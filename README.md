
# QRTools

A small utility to generate QR codes for contact vCards or mailto links.

## Install dependencies

```
pip3 install qrcode[pil]
```

## Examples

- Email QR:
```
python3 contact_qr.py --mailto your@email.com -o ~/Desktop/email-qr.png
```

- vCard (name, org, email, phone):
```
python3 contact_qr.py --vcard --name "Mateus Jose Come"   --org "IAM - IP | Dpt. of Crop Protection and Biotechnology"   --email mateusjcome@gmail.com --phone +258843692327   -o ~/Desktop/contact-qr.png
```

- vCard with address and title:
```
python3 contact_qr.py --vcard --name "Jane Doe" --title "Researcher"   --org "IAM - IP" --email jane@example.com --phone +258841234567   --street "Rua X 123" --city Maputo --region Maputo --postal 1100   --country Mozambique -o ~/Desktop/jane-qr.png
```

The QR encodes a vCard 3.0 string, which most phone scanners recognize.
