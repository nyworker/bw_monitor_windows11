import win32pdh
import time
import argparse
import sys

def get_nic_instances():
    """Returns a list of all available NIC instance names."""
    try:
        _, instances = win32pdh.EnumObjectItems(None, None, "Network Interface", win32pdh.PERF_DETAIL_WIZARD)
        return instances
    except Exception as e:
        print(f"Error accessing Performance Counters: {e}")
        return []

def log_bandwidth(nic_name, interval=1.0):
    """Logs bandwidth for a specific NIC instance."""
    query = win32pdh.OpenQuery()
    
    # We add two counters: Bytes Received and Bytes Sent
    try:
        path_rx = win32pdh.MakeCounterPath((None, "Network Interface", nic_name, None, -1, "Bytes Received/sec"))
        path_tx = win32pdh.MakeCounterPath((None, "Network Interface", nic_name, None, -1, "Bytes Sent/sec"))
        
        handle_rx = win32pdh.AddCounter(query, path_rx)
        handle_tx = win32pdh.AddCounter(query, path_tx)
    except Exception as e:
        print(f"Error: Could not find counters for '{nic_name}'.")
        print("Use --list-nics to see exact names.")
        return

    print(f"Logging bandwidth for: {nic_name}")
    print("Press Ctrl+C to stop.\n")
    print(f"{'Time':<10} | {'Download':<15} | {'Upload':<15}")
    print("-" * 45)

    try:
        # Initial sample to prime the counters
        win32pdh.CollectQueryData(query)
        
        while True:
            time.sleep(interval)
            win32pdh.CollectQueryData(query)
            
            # Fetch formatted values
            _, rx_val = win32pdh.GetFormattedCounterValue(handle_rx, win32pdh.PDH_FMT_DOUBLE)
            _, tx_val = win32pdh.GetFormattedCounterValue(handle_tx, win32pdh.PDH_FMT_DOUBLE)
            
            # Convert Bytes/sec to Mbps
            rx_mbps = (rx_val * 8) / 1_000_000
            tx_mbps = (tx_val * 8) / 1_000_000
            
            timestamp = time.strftime("%H:%M:%S")
            print(f"{timestamp:<10} | {rx_mbps:>8.2f} Mbps | {tx_mbps:>8.2f} Mbps", end="\r")
            
    except KeyboardInterrupt:
        print("\n\nLogging stopped by user.")
    finally:
        win32pdh.CloseQuery(query)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Windows NIC Bandwidth Monitor")
    parser.add_argument("--list-nics", action="store_true", help="List all available network interfaces")
    parser.add_argument("--nic", type=str, help="The name of the NIC to monitor")
    parser.add_argument("--interval", type=float, default=1.0, help="Sampling interval in seconds (default: 1.0)")

    args = parser.parse_args()

    if args.list_nics:
        nics = get_nic_instances()
        print("Available Network Interfaces:")
        for nic in nics:
            print(f" - {nic}")
        sys.exit(0)

    if args.nic:
        log_bandwidth(args.nic, args.interval)
    else:
        parser.print_help()