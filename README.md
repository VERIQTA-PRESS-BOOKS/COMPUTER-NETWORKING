# Computer Networking

**Fundamentals, Cloud Infrastructure, Security and Troubleshooting**

Ann Ogechi Felix · VERIQTA PRESS · First Edition

Use this companion alongside the book. It provides copy-ready Python and shell scripts, configuration files, and input data for the exercises.

## Start here

1. Choose your chapter in the table below.
2. Open its guide for prerequisites and commands. Download individual files using **Raw**, or download the full companion from **Code → Download ZIP**. Keep related files together.
3. Run the examples from the chapter folder. Use the book for topology, expected results, and cleanup.

```bash
git clone https://github.com/VERIQTA-PRESS-BOOKS/COMPUTER-NETWORKING.git
cd COMPUTER-NETWORKING/chapters/04
python3 subnet_calculator.py 192.168.10.25/26
```

## Chapter guide

| Chapter | What you can do |
| --- | --- |
| [1. Introduction to Computer Networking](chapters/01/README.md) | Follow a request and inspect addresses, routes, and listening sockets. |
| [2. Network Fundamentals, Models and Communication](chapters/02/README.md) | Observe network layers, encapsulation, and transport behavior. |
| [3. Ethernet, Switching and Local Area Networks](chapters/03/README.md) | Inspect Linux interfaces and review a VLAN switch configuration. |
| [4. IP Addressing and Subnetting](chapters/04/README.md) | Calculate address ranges and check network allocations for overlapping prefixes. |
| [5. Routing and Network Path Analysis](chapters/05/README.md) | Compare longest-prefix routing and shortest-path selection. |
| [6. Transport Protocols, Ports and Sockets](chapters/06/README.md) | Run TCP and UDP clients and servers on loopback. |
| [7. Network Address Translation](chapters/07/README.md) | Read Linux connection-tracking capacity and review NAT rules. |
| [8. DNS and Network Time Synchronization](chapters/08/README.md) | Check DNS resolution with an explicit record type or resolver. |
| [9. TLS, HTTPS and Secure Communication](chapters/09/README.md) | Verify an HTTPS endpoint and run a local TLS server. |
| [10. HTTP and Application Layer Protocols](chapters/10/README.md) | Run the local HTTP API and check its health endpoint. |
| [11. Proxies, Load Balancers and Traffic Management](chapters/11/README.md) | Start local backends, validate proxy configuration, and measure request distribution. |
| [12. Network Security, Firewalls and VPNs](chapters/12/README.md) | Validate nftables syntax and read connection-tracking status. |
| [13. Cloud Networking and Hybrid Infrastructure](chapters/13/README.md) | Check CIDR overlaps and audit AWS route tables. |
| [14. Container and Kubernetes Networking](chapters/14/README.md) | Run the Compose example or inspect Kubernetes service endpoints. |
| [15. Network Architecture, System Design and Scalability](chapters/15/README.md) | Estimate capacity, calculate latency percentiles, and exercise a local service. |
| [16. Network Operations, Automation and Observability](chapters/16/README.md) | Review log events, compare configuration state, and validate device data. |
| [17. Network Troubleshooting and Diagnostics](chapters/17/README.md) | Collect diagnostic evidence and reproduce an intermittent local server response. |

## Set up your lab

- **Python** — Use Python 3.10 or later. Most examples use only its standard library. Chapters 8 and 13 list their additional dependencies in `requirements.txt`.
- **Linux** — Use a Linux VM for network namespaces, nftables, conntrack, and tools such as `ip` and `ss`. Take a snapshot before changing interfaces or firewall rules.
- **Containers and cloud** — Use a dedicated practice environment for Docker, Kubernetes, and Terraform. Follow the chapter’s cleanup steps. Cloud resources may incur charges.
- **Practice targets** — Use loopback, your lab hosts, and systems you administer. Keep real credentials, private keys, and diagnostic reports out of the repository.

## Report a problem

[Open an issue](https://github.com/VERIQTA-PRESS-BOOKS/COMPUTER-NETWORKING/issues/new) with the chapter, filename, command, operating system, and relevant error. Remove secrets and private network details before posting.

[VERIQTA PRESS](https://www.veriqtapress.com)

## Appendix D

Download the [network formulas](appendices/d/network_formulas.py) and their
[unit tests](appendices/d/test_network_formulas.py) into the same folder. Run
`python3 -m unittest -v test_network_formulas.py` from that folder.

[First Edition corrections](ERRATA.md)

## License

The companion files are licensed for individual, noncommercial study and
private lab practice. See the [VERIQTA PRESS Companion Materials License](LICENSE)
for the full terms and permissions.
