import socket
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed


HOST = "127.0.0.1"

SERVICE_NAMES = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    5432: "PostgreSQL",
    8080: "HTTP-Alt",
    135: "MS-RPC",
    445: "SMB",
}


def scan_port(port, timeout):
    """Check whether a TCP port is open on localhost."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((HOST, port))

            if result == 0:
                service = SERVICE_NAMES.get(port, "Unknown")
                return port, service

    except socket.timeout:
        pass
    except OSError:
        pass

    return None


def scan_ports(start_port, end_port, timeout, workers):
    """Scan a port range on localhost using multiple threads."""
    print(f"\nScanning {HOST}")
    print(f"Ports: {start_port}-{end_port}")
    print(f"Timeout: {timeout} seconds\n")

    open_ports = []

    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = [
            executor.submit(scan_port, port, timeout)
            for port in range(start_port, end_port + 1)
        ]

        for future in as_completed(futures):
            result = future.result()

            if result:
                open_ports.append(result)

    open_ports.sort()

    print("-" * 40)
    print(f"{'PORT':<10}{'PROTOCOL':<12}{'SERVICE'}")
    print("-" * 40)

    if open_ports:
        for port, service in open_ports:
            print(f"{port:<10}{'TCP':<12}{service}")
    else:
        print("No open ports found.")

    print("-" * 40)
    print(f"Scan complete. Open ports found: {len(open_ports)}")


def main():
    parser = argparse.ArgumentParser(
        description="Authorized Local Port & Service Inspector"
    )

    parser.add_argument(
        "--start",
        type=int,
        default=1,
        help="Starting port (default: 1)",
    )

    parser.add_argument(
        "--end",
        type=int,
        default=1024,
        help="Ending port (default: 1024)",
    )

    parser.add_argument(
        "--timeout",
        type=float,
        default=0.5,
        help="Connection timeout in seconds (default: 0.5)",
    )

    parser.add_argument(
        "--workers",
        type=int,
        default=100,
        help="Number of scanning threads (default: 100)",
    )

    args = parser.parse_args()

    if not (1 <= args.start <= 65535):
        parser.error("Starting port must be between 1 and 65535.")

    if not (1 <= args.end <= 65535):
        parser.error("Ending port must be between 1 and 65535.")

    if args.start > args.end:
        parser.error("Starting port must be less than or equal to ending port.")

    if not (0.05 <= args.timeout <= 10):
        parser.error("Timeout must be between 0.05 and 10 seconds.")

    if not (1 <= args.workers <= 500):
        parser.error("Workers must be between 1 and 500.")

    scan_ports(args.start, args.end, args.timeout, args.workers)


if __name__ == "__main__":
    main()