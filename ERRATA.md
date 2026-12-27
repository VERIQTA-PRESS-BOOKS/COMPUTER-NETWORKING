# First Edition corrections

Use the updated digital edition alongside the current files on `main`.

| Location | Correction |
| --- | --- |
| Chapter 6, Listing 6.1 | Requests up to 65,536 bytes are accepted. The server uses a short ACK when prefixing and echoing the request would exceed the frame limit. |
| Appendix D, D.69 | For a conventional IPv4 subnet, the required prefix is `32 - ceil(log2(H + 2))`, where `H` is the number of usable host addresses. |
| Appendix I, Chapter 4 | The six worked workbook answers continue on page 1744. |
| Chapter 11, HAProxy configuration | Use `stats socket unix@./haproxy.sock mode 600 level admin` for a Unix-domain socket in the lab directory. |
