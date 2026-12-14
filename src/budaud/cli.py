import argparse
import sys

from .bluez import get_battery_percentage


def main():
	parser = argparse.ArgumentParser(
		prog="budaud",
		description="Monitor your Bluetooth earbuds battery."
	)

	parser.add_argument(
		"--device",
		required=True,
		help="Bluetooth MAC address of your earbuds"
	)

	args = parser.parse_args()

	try:
		percentage= get_battery_percentage(args.device)

		print(f"BudAud battery level: {percentage}%")

	except Exception as error:
		print(f"Bluetooth error: {error}", file= sys.stderr)
		sys.exit(1)


if __name__=="__main__":
	main()
