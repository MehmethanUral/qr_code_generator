import qrcode
import argparse
import sys

def create_qr_code(data, output_file, box_size, border, fill_color, back_color):
    try:
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=box_size,
            border=border,
        )

        qr.add_data(data)
        qr.make(fit=True)

        img = qr.make_image(fill_color=fill_color, back_color=back_color)

        img.save(output_file)

        print(f"Success! The QR code has been saved as '{output_file}'.")

    except Exception as e:
        print(f"An error occurred: {e}", file=sys.stderr)
        sys.exit(1)

def main():

    parser = argparse.ArgumentParser(description="Create a QR Code for text or a link.")

    parser.add_argument("data", help="Data to be converted into a QR code (text or URL).")

    parser.add_argument("-o", "--output", dest="output_file", default="qr_code.png", help="Name of the output file to be saved (default: qr_code.png)")

    parser.add_argument("--box-size",
                        type=int,
                        default=10,
                        dest="box_size",
                        help="The pixel size of each box in the QR code (default: 10)"
                        )
    
    parser.add_argument("--border",
                        type=int,
                        default=4,
                        help="Margin thickness (default: 4)"
                        )
    
    parser.add_argument("--fill-color",
                        dest="fill_color",
                        default="black",
                        help="QR code color (default: black)"
                        )
    
    parser.add_argument("--back-color",
                        dest="back_color",
                        default="white",
                        help="Background color (default: white)"
                        )
    

    args = parser.parse_args()

    create_qr_code(
        data = args.data,
        output_file=args.output_file,
        border=args.border,
        box_size=args.box_size,
        fill_color=args.fill_color,
        back_color=args.back_color
    )

if __name__ == "__main__":
    main()

